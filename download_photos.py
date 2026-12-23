#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Downloads personal photos from a GEDCOM file (MyHeritage export) into the "Photos" folder
and writes Photos/photos.js so family_tree.html displays the images in the person cards.

Usage (in the folder containing family_tree.html):
    python download_photos.py MyFamilyTree.ged
    (on Windows, you may need "py" instead of "python")

Options:
    --out DIR          Target folder (default: "Photos" next to this script)
    --threads N        Concurrent downloads (default: 6)
    --check-only       Do not download anything, only inspect
    --no-resize        Keep original size (otherwise resized to max. 240x300)
    --max-w N          Maximum width when resizing (default: 240)
    --max-h N          Maximum height when resizing (default: 300)
    --quality N        JPEG quality 1-95 when resizing (default: 84)
    --re-resize        Resize already downloaded photos retroactively

IMPORTANT: MyHeritage adds an expiration date to photo links (usually 7 days after
export). If the file is older, the server returns HTTP 403. In that case, re-export
the GEDCOM file from MyHeritage and run this script immediately.
"""
import argparse, base64, concurrent.futures as cf, datetime, io, json, os, re, sys, time
import urllib.error, urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

try:
    from PIL import Image, ImageOps
    HAS_PIL = True
except ImportError:
    HAS_PIL = False


def read_ged(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp1252"):
        try:
            return raw.decode(enc).splitlines()
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", "replace").splitlines()


def select_photos(lines):
    """Returns {person_id: {url, crop|None, size}} - the main photo per person."""
    line_re = re.compile(r"^\s*(\d+)\s+(?:(@[^@]*@)\s+)?(\S+)(?:\s(.*))?$")
    people, cur, obj, last_tag = {}, None, None, None
    for raw in lines:
        m = line_re.match(raw)
        if not m:
            continue
        lv, xref, tag, val = int(m.group(1)), m.group(2), m.group(3).upper(), (m.group(4) or "")
        if tag == "CONC" and last_tag is not None and obj is not None:
            obj[last_tag] = obj.get(last_tag, "") + val
            continue
        if lv == 0:
            cur = xref if tag == "INDI" else None
            obj = None
            if cur:
                people[cur] = []
        elif cur and lv == 1:
            if tag == "OBJE":
                obj = {}
                people[cur].append(obj)
            else:
                obj = None
        elif cur and obj is not None and lv == 2:
            obj[tag] = val.strip()
            last_tag = tag
    result = {}
    for pid, objs in people.items():
        objs = [o for o in objs if o.get("FILE", "").lower().startswith("http")]
        choice = next((o for o in objs if o.get("_PRIM") == "Y"), None)
        if choice is None:
            choice = next((o for o in objs if o.get("_PERSONALPHOTO") == "Y"), None)
        if choice is None:
            continue
        crop = None
        pos = choice.get("_POSITION", "").split()
        if choice.get("_PRIM") != "Y" and len(pos) == 4 and all(p.lstrip("-").isdigit() for p in pos):
            crop = [int(p) for p in pos]
        try:
            size = int(choice.get("_FILESIZE", "0") or 0)
        except ValueError:
            size = 0
        result[pid] = {"url": choice["FILE"], "crop": crop, "size": size}
    return result


def expiration_date(url):
    m = re.search(r"/e/1/([^/]+)/", url)
    if not m:
        return None
    try:
        b = base64.b64decode(m.group(1) + "==").decode("latin1")
        e = re.search(r"[&?]e=(\d+)", b)
        return datetime.datetime.fromtimestamp(int(e.group(1))) if e else None
    except Exception:
        return None


def make_filename(pid, url, as_jpg=False):
    base = re.sub(r"[^A-Za-z0-9_-]", "_", pid.strip("@"))
    if as_jpg:
        return base + ".jpg"
    ext = os.path.splitext(url.split("?")[0])[1].lower()
    if ext not in (".jpg", ".jpeg", ".png", ".gif", ".webp"):
        ext = ".jpg"
    return base + ext


def is_image(data):
    return (
        data[:3] == b"\xff\xd8\xff"
        or data[:4] == b"\x89PNG"
        or data[:4] == b"GIF8"
        or (data[:4] == b"RIFF" and data[8:12] == b"WEBP")
    )


def save_image(data, target, resize=True, max_w=240, max_h=300, quality=84, crop=None):
    """Saves image data (optionally resized & cropped).
    Returns (saved_filename, keep_crop)."""
    if not resize or not HAS_PIL:
        tmp = target + ".part"
        with open(tmp, "wb") as f:
            f.write(data)
        os.replace(tmp, target)
        return os.path.basename(target), bool(crop)

    im = Image.open(io.BytesIO(data))
    im = ImageOps.exif_transpose(im)

    keep_crop = False
    if crop and len(crop) == 4:
        x1, y1, x2, y2 = crop
        w, h = im.size
        if x2 > x1 and y2 > y1 and x1 < w and y1 < h:
            im = im.crop((max(0, x1), max(0, y1), min(w, x2), min(h, y2)))
        else:
            keep_crop = True

    im.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)

    base, _ = os.path.splitext(target)
    out_path = base + ".jpg"
    if im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", im.size, (255, 255, 255))
        if im.mode == "P":
            im = im.convert("RGBA")
        alpha = im.split()[-1] if "A" in im.mode else None
        bg.paste(im.convert("RGB"), mask=alpha)
        im = bg
    elif im.mode != "RGB":
        im = im.convert("RGB")

    tmp = out_path + ".part"
    im.save(tmp, format="JPEG", quality=quality, optimize=True, progressive=True)
    os.replace(tmp, out_path)
    if out_path != target and os.path.exists(target):
        os.remove(target)
    return os.path.basename(out_path), keep_crop


def fetch_photo(url, target, resize=True, max_w=240, max_h=300, quality=84, crop=None):
    """Returns (ok, message, saved_filename, keep_crop)."""
    last_err = ""
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "image/*,*/*"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            if not data or not is_image(data):
                return False, "no image data received", "", False
            name, keep_crop = save_image(data, target, resize, max_w, max_h, quality, crop)
            return True, "", name, keep_crop
        except urllib.error.HTTPError as e:
            if e.code in (400, 401, 403, 404, 410):
                return False, "HTTP %d" % e.code, "", False
            last_err = "HTTP %d" % e.code
        except Exception as e:
            last_err = str(e)
        time.sleep(1.5 * (attempt + 1))
    return False, last_err, "", False


def main():
    ap = argparse.ArgumentParser(description="Download personal photos from a GEDCOM file")
    ap.add_argument("ged")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "Photos"))
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--check-only", action="store_true")
    ap.add_argument("--no-resize", action="store_true", help="Save photos in original size")
    ap.add_argument("--max-w", type=int, default=240, help="Maximum width in pixels (default: 240)")
    ap.add_argument("--max-h", type=int, default=300, help="Maximum height in pixels (default: 300)")
    ap.add_argument("--quality", type=int, default=84, help="JPEG quality 1-95 (default: 84)")
    ap.add_argument("--re-resize", action="store_true", help="Resize already downloaded photos retroactively")
    a = ap.parse_args()

    resize = not a.no_resize
    if resize and not HAS_PIL:
        print("Note: Pillow is not installed (pip install pillow) - photos will be saved unresized.")
        resize = False

    photos = select_photos(read_ged(a.ged))
    total_size = sum(f["size"] for f in photos.values())
    print("%d people with photos, approx. %.1f MB total" % (len(photos), total_size / 1e6))
    if not photos:
        return 1
    exp_dates = sorted(filter(None, (expiration_date(f["url"]) for f in photos.values())))
    if exp_dates:
        print("Links expire on: %s" % exp_dates[0].strftime("%Y-%m-%d %H:%M"), end="")
        if exp_dates[0] < datetime.datetime.now():
            print("  --> EXPIRED (downloads will likely fail with HTTP 403)")
        else:
            print()
    if a.check_only:
        return 0
    os.makedirs(a.out, exist_ok=True)

    todo, done = [], {}
    re_resized = 0
    for pid, f in photos.items():
        orig_name = make_filename(pid, f["url"], as_jpg=False)
        target_name = make_filename(pid, f["url"], as_jpg=resize)
        orig_path = os.path.join(a.out, orig_name)
        target_path = os.path.join(a.out, target_name)

        existing = None
        if os.path.exists(target_path) and os.path.getsize(target_path) > 0:
            existing = target_path
        elif os.path.exists(orig_path) and os.path.getsize(orig_path) > 0:
            existing = orig_path

        if existing:
            if a.re_resize and resize:
                try:
                    with open(existing, "rb") as fp:
                        data = fp.read()
                    saved_name, keep_crop = save_image(
                        data, existing, True, a.max_w, a.max_h, a.quality, f["crop"]
                    )
                    entry = {"f": saved_name}
                    if keep_crop and f["crop"]:
                        entry["c"] = f["crop"]
                    done[pid.strip("@")] = entry
                    re_resized += 1
                    continue
                except Exception as e:
                    print("  Warning: %s could not be re-resized (%s)" % (existing, e))
            entry = {"f": os.path.basename(existing)}
            if f["crop"]:
                entry["c"] = f["crop"]
            done[pid.strip("@")] = entry
        else:
            todo.append((pid, f["url"], target_path, f["crop"]))

    if re_resized:
        print("%d existing photos re-resized." % re_resized)
    print("%d already present, %d to download" % (len(done), len(todo)))

    errors = []
    samples = todo[:3]
    if samples:
        res = [fetch_photo(u, p, resize, a.max_w, a.max_h, a.quality, crop) for _, u, p, crop in samples]
        for (pid, _, _, crop), (ok, msg, saved_name, keep_crop) in zip(samples, res):
            if ok:
                entry = {"f": saved_name}
                if keep_crop and crop:
                    entry["c"] = crop
                done[pid.strip("@")] = entry
            else:
                errors.append((pid, msg))
        if not any(ok for ok, _, _, _ in res) and not done:
            print("The first downloads failed (%s)." % res[0][1])
            print("The links have likely expired: re-export the GEDCOM file from MyHeritage and run this script immediately.")
            return 2
        todo = todo[len(samples):]

    num = 0
    with cf.ThreadPoolExecutor(max_workers=max(1, a.threads)) as ex:
        futs = {
            ex.submit(fetch_photo, u, p, resize, a.max_w, a.max_h, a.quality, crop): (pid, crop)
            for pid, u, p, crop in todo
        }
        for fut in cf.as_completed(futs):
            pid, crop = futs[fut]
            ok, msg, saved_name, keep_crop = fut.result()
            num += 1
            if ok:
                entry = {"f": saved_name}
                if keep_crop and crop:
                    entry["c"] = crop
                done[pid.strip("@")] = entry
            else:
                errors.append((pid, msg))
            if num % 50 == 0 or num == len(futs):
                print("  %d / %d" % (num, len(futs)))

    with open(os.path.join(a.out, "photos.js"), "w", encoding="utf-8") as f:
        f.write("/* automatically generated by download_photos.py */\nwindow.PHOTOS = ")
        json.dump(done, f, ensure_ascii=False, indent=0)
        f.write(";\n")
    print("Done: %d photos usable, %d failed." % (len(done), len(errors)))
    for pid, msg in errors[:10]:
        print("  Error for %s: %s" % (pid, msg))
    if errors:
        print("You can run this script again; existing photos will be skipped.")
    print("Reload family_tree.html (F5) and reopen the GEDCOM file.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
