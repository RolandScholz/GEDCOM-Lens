# GEDCOM Lens

[English](README.md) | [Deutsch](README.de.md) | **Español**

Un visor GEDCOM interactivo basado en navegador para árboles genealógicos. La aplicación se ejecuta completamente de forma local en el navegador (no requiere servidor ni subir archivos), funciona sin problemas tanto en ordenadores de escritorio como en smartphones y tabletas, y combina un renderizado rápido en canvas con potentes herramientas de análisis genealógico.

![GEDCOM Lens Screenshot](screenshot.png)

## Características

### Árbol genealógico interactivo y navegación
* **100 % local y privado:** Lee archivos `.ged`, `.gedcom` o `.txt` directamente en tu navegador (admite UTF-8, UTF-16 LE/BE, Windows-1252 y reparación automática de errores de codificación/mojibake). Nunca se sube ningún dato.
* **Desplazamiento y zoom fluidos:** Zoom con la rueda del ratón, desplazamiento arrastrando, gesto de pellizco en pantallas táctiles y navegación completa por teclado (teclas de `Flecha`, `Shift` para desplazamiento rápido, `+`/`-`/`RePág`/`AvPág`, `Inicio` para encajar todo, `Esc` para cerrar/limpiar).
* **Minimapa:** Mapa general interactivo en la esquina en escritorio que se actualiza con la vista y los filtros activos; haz clic o arrastra para saltar al instante.
* **Vista completa:** Muestra todo el árbol conectado con carriles dedicados para minimizar cruces, además de un modo opcional **«Forzar 0 cruces»** que añade tarjetas duplicadas de referencia (`↪`).
* **Vista de antepasados y descendientes:** Gráfico de linaje centrado en cualquier persona con interruptores para **hermanos de antepasados** y **hermanos propios**, botón de historial **Persona anterior** y navegación haciendo clic para reconstruir la vista.
* **Gráfico de abanico:** Visualiza los antepasados de una persona como un abanico semicircular radial a través de múltiples generaciones, facilitando detectar ramas, antepasados faltantes y patrones de color por país de nacimiento o apellido de un vistazo. Haz clic en cualquier sector para inspeccionar a esa persona.
* **Mapa del mundo:** Visualiza de forma interactiva los lugares de nacimiento y defunción en un mapa mundial sin conexión (con desplazamiento/zoom, filtros para *Ambos*, *Lugares de nacimiento* y *Lugares de defunción*, panel lateral con las personas por país y compatibilidad con `countries.js` y `mycountries.js`).
* **Interfaz móvil adaptable:** Barra superior compacta, menú desplegable lateral, panel inferior de información de la persona y chip de enfoque adaptados para smartphones y tabletas.
* **Temas y varios idiomas:** Admite los temas **Auto**, **Claro** y **Oscuro** (sigue la preferencia del sistema por defecto) y cambia en directo entre **alemán (DE)**, **inglés (EN)** y **español (ES)**.

### Detalles de la persona y modo de enfoque
* **Panel de información completo:** Muestra nombres completos (incluidos apellidos de casado, apodos y alias), eventos de nacimiento/bautismo/defunción/entierro, profesión, hechos, descripciones físicas, residencias, registros de censo, matrimonios/divorcios, URL clicables en notas y citas de fuentes desplegables con el ID GEDCOM.
* **Fotos de retrato:** Carga y recorta retratos automáticamente desde `Photos/` mediante `Photos/photos.js`.
* **Modo de enfoque:** Resalta **Ambos**, **Antepasados** o **Descendientes** de la persona seleccionada, hace zoom directamente al subgrafo resaltado o activa **Solo enfoque** para ocultar personas y líneas no relacionadas.
* **Insignias de matrimonio y aniversarios:** Muestra fechas de matrimonio directamente en las líneas de pareja y destaca próximos cumpleaños (`🎂`), aniversarios de fallecimiento (`🕯️`) y aniversarios de boda (`💍`) en los próximos 10 días en las tarjetas (y en los próximos 3 días en las estadísticas globales).

### Búsqueda y calculadora de parentesco
* **Búsqueda rápida:** Búsqueda instantánea por nombre directamente en la cabecera con selección por teclado y recuento de coincidencias.
* **Búsqueda avanzada de personas:** Crea consultas multigrupo **AND / OR / NOT** por nombres, fechas de nacimiento/defunción/matrimonio (exacta, año o rango), lugares, residencias, profesión, religión, educación, notas, fuentes, sexo, inmigración (incluida la inferida) y más, con manejo opcional de coincidencias inciertas y ordenación por nombre o año de nacimiento.
* **Calculadora de parentesco:** Elige dos personas cualesquiera (mediante búsqueda o tocando directamente en el árbol) para calcular parentesco consanguíneo, vínculos por matrimonio, rutas no consanguíneas más cortas, distancia generacional y **múltiples rutas de parentesco** (colapso de pedigrí/implex), junto con un diagrama interactivo de la ruta.

### Codificación por colores y leyendas
* **Tres modos de color:** Colorea tarjetas por **Sexo**, **País de nacimiento** o **Apellido** (admite apellidos compuestos y partículas).
* **Leyenda interactiva:** Haz clic en cualquier país o apellido para resaltar y recorrer las coincidencias (`◀` / `▶`) en todo el árbol.
* **Asignación de lugares no reconocidos:** Asigna lugares de nacimiento no reconocidos a países directamente en la interfaz, guarda alias en `localStorage`, expórtalos para `mycountries.js` y haz clic en **Recargar tabla** para aplicar los cambios en directo.

### Análisis y calidad de datos
* **Detección de duplicados:** Encuentra posibles duplicados mediante coincidencia **Exacta** o **Difusa** (Jaro-Winkler) con tolerancia de años configurable, umbral de similitud de nombres, comprobación de sexo y lugar de nacimiento, y bonificación por parientes compartidos. Visualiza clústeres como grafo de comparación o inspecciona un **diagrama de conexión** con pistas automáticas que explican por qué pueden haber surgido duplicados.
* **Comprobación de coherencia:** Revisa el árbol en busca de errores, advertencias y avisos informativos en cuatro categorías:
  * **Fechas:** Nacimiento posterior a defunción, edades extremas (>110 años), fechas futuras, eventos antes del nacimiento o después de la defunción, y matrimonios fuera de la vida de un cónyuge.
  * **Familia:** Hijos nacidos antes del nacimiento o después de la defunción de un progenitor (con margen póstumo para padres), y progenitores inusualmente jóvenes o mayores.
  * **Nombres y formato:** Años de dos dígitos, espacios dobles en nombres y apellidos de casada introducidos como apellidos de soltera.
  * **Duplicados / Múltiples:** Varios registros de nacimiento, defunción o matrimonio para la misma persona o pareja.
* **Estadísticas (globales y por persona):** Consulta KPIs generales (personas, familias, generaciones, fotos, distribución por sexo, persona más antigua/joven) y desgloses por persona (parientes consanguíneos, antepasados, descendientes, hermanos/medio hermanos, colapso de pedigrí), además de gráficos de barras de distribución por país, esperanza de vida media/máxima, media de hijos por progenitor, top 20 de apellidos, nombres, lugares de nacimiento y próximos aniversarios.

## Archivos necesarios y opcionales

Todos los archivos deben colocarse en el mismo directorio:

* **`gedcom-lens.html`** *(obligatorio)* – La aplicación principal (interfaz, cálculo de diseño y lógica de renderizado). Puede abrirse directamente con doble clic en tu navegador.
* **`i18n.js`** *(obligatorio)* – Cadenas de traducción y localización de la interfaz de usuario. Cargado por `gedcom-lens.html` e incluido automáticamente al empaquetar con `bundle_gedcom_lens.py`.
* **`search.js`** *(obligatorio)* – Lógica de búsqueda avanzada de personas (análisis de fechas, coincidencias de inmigración y evaluación de consultas). Cargado por `gedcom-lens.html` e incluido automáticamente al empaquetar con `bundle_gedcom_lens.py`.
* **`family_tree.js`** *(recomendado)* – Los datos del árbol genealógico.
  * Si **`family_tree.js`** está presente en la carpeta, el árbol genealógico se carga automáticamente al inicio y los botones «Abrir GEDCOM» se ocultan.
  * Como alternativa, cuando se sirve mediante un servidor web local, la aplicación busca automáticamente **`family_tree.ged`**, o puedes seleccionar cualquier archivo `.ged` manualmente mediante el botón Abrir o arrastrando y soltando.
* **`countries.js`** *(recomendado)* – Tabla de asignación estándar (`window.COUNTRIES_TEXT`) para asociar automáticamente lugares de nacimiento a países y colorear a las personas en consecuencia.
* **`world.js`** *(opcional)* – Datos detallados del mapa mundial sin conexión (`window.WORLD_GEOJSON`) para la vista de mapa mundial. Si se omite, se usa un contorno de continentes simplificado integrado como respaldo.
* **`mycountries.js`** *(opcional, ignorado por Git)* – Adiciones/anulaciones personales (`window.MY_COUNTRIES_TEXT`) que se **fusionan sobre `countries.js`**. Pon aquí solo tus propios países o regiones para poder actualizar `countries.js` desde el repositorio sin conflictos de fusión.
* **`Photos/` con `Photos/photos.js`** *(opcional)* – Carpeta para fotos de retrato. El archivo `photos.js` (`window.PHOTOS`) asigna los ID de GEDCOM a sus respectivos archivos de imagen y rectángulos de recorte opcionales.

### Personalizar asignaciones de países (`mycountries.js`)

Para añadir ciudades locales, topónimos históricos o grafías adicionales sin editar el `countries.js` estándar, crea un archivo `mycountries.js` en el mismo directorio:

```js
window.MY_COUNTRIES_TEXT = `
[Countries]
# Añade aquí nombres de países o grafías adicionales si lo necesitas

[Regions]
Germany = mi pueblo, otra aldea
`;
```

Las entradas de `mycountries.js` se fusionan con `countries.js` (también puedes exportar los lugares no reconocidos asignados en la interfaz desde la leyenda y pegarlos bajo `[Regions]`). Como `mycountries.js` figura en `.gitignore`, tus entradas personales no se subirán a Git.

Tras editar `mycountries.js` (o `countries.js`), haz clic en **«Recargar tabla»** en la leyenda para aplicar los cambios de inmediato.

## Uso

### 1. Descargar los archivos

Descarga **`gedcom-lens.html`** junto con **todos los archivos `*.js`** del repositorio y colócalos en la **misma carpeta** de tu ordenador:

* `gedcom-lens.html`
* `i18n.js`
* `search.js`
* `countries.js`
* *(opcional)* `world.js` – datos detallados del mapa mundial sin conexión
* *(opcional)* `mycountries.js` – tus adiciones personales de países/regiones
* *(opcional)* `family_tree.js` – datos del árbol genealógico preconvertidos (creados con `ged_to_js.py`)
* *(opcional)* carpeta `Photos/` con `Photos/photos.js` y tus retratos

> **Importante:** No abras `gedcom-lens.html` por separado sin los archivos `*.js` en la misma carpeta: las traducciones, la búsqueda y la codificación por colores de países no funcionarán a menos que crees un paquete independiente (consulta la Opción B más abajo).

### 2. Ejecutar GEDCOM Lens

Tienes tres opciones para iniciar y compartir el visor:

#### Abrir directamente en línea

Abre **[https://rolandscholz.github.io/GEDCOM-Lens/gedcom-lens.html](https://rolandscholz.github.io/GEDCOM-Lens/gedcom-lens.html)** directamente en tu navegador y luego carga tu archivo `.ged` arrastrando y soltando o mediante **«Abrir …»**.

#### Opción A: Abrir `gedcom-lens.html` directamente (recomendado para uso local)

1. Haz doble clic en **`gedcom-lens.html`** para abrirlo en un navegador web moderno (Chrome, Edge, Firefox, Safari).
2. Carga tu árbol genealógico:
   * **Carga automática:** Si `family_tree.js` está en la misma carpeta, se carga automáticamente al iniciar. (Al usar un servidor web local, `family_tree.ged` también se carga automáticamente si existe.)
   * **Carga manual:** Si no hay ningún `family_tree.js`, **arrastra y suelta** un archivo `.ged` (o `.gedcom` / `.txt`) en la ventana del navegador, o haz clic en **«Abrir …»** / **«Abrir GEDCOM …»** en la barra de herramientas para seleccionarlo en tu disco.
3. Todo se ejecuta localmente en tu navegador: no se sube ningún dato a ningún servidor.

#### Opción B: Crear un único archivo independiente (`gedcom-lens_complete.html`)

Si deseas un **único archivo HTML** que puedas copiar fácilmente a un smartphone, enviar a familiares o abrir sin mantener los archivos `*.js` ni la carpeta `Photos/` junto a él, empaqueta todo con **`bundle_gedcom_lens.py`** (requiere Python 3):

1. Asegúrate de que `gedcom-lens.html`, todos los archivos `*.js` (y opcionalmente `Photos/`) estén en la misma carpeta que `bundle_gedcom_lens.py`.
2. Abre una terminal (Símbolo del sistema, PowerShell o Bash) en esa carpeta y ejecuta:
   ```bash
   python bundle_gedcom_lens.py
   ```
   *(Opciones adicionales: `--dir <carpeta>` para especificar otro directorio de origen, `--out <archivo.html>` para elegir un nombre de archivo de salida personalizado.)*
3. Esto crea **`gedcom-lens_complete.html`**, que incrusta todos los archivos JavaScript (y las fotos de `Photos/`) directamente dentro de un solo archivo HTML.
4. Abre **`gedcom-lens_complete.html`** en cualquier navegador moderno. Si `family_tree.js` estaba presente durante el empaquetado, el árbol se abre inmediatamente; de lo contrario, arrastra y suelta tu archivo `.ged` en la ventana del navegador o haz clic en **«Abrir …»**.

### 3. Consejos rápidos una vez abierto

* **Navegar:** Arrastra para desplazarte, usa la rueda (o pellizca en pantallas táctiles) para hacer zoom, o utiliza las teclas de `Flecha` y `+` / `-` / `Inicio`.
* **Inspeccionar una persona:** Haz clic o toca cualquier cuadro para abrir el panel de información y resaltar sus antepasados y descendientes.
* **Explorar vistas y análisis:** Usa el menú **Vistas** (*Vista completa*, *Antepasados y descendientes*, *Gráfico de abanico*, *Parentesco*), el botón **Buscar** para consultas avanzadas y el menú **Análisis** (*Duplicados*, *Coherencia*, *Estadísticas*).
* **Cambiar color, tema o idioma:** Usa los desplegables de la barra superior (o el menú `☰` en móvil) para cambiar entre Sexo/País/Apellido, temas Auto/Claro/Oscuro y DE/EN/ES.

## Herramientas

* `bundle_gedcom_lens.py`: Empaqueta `gedcom-lens.html`, `i18n.js`, `search.js`, `family_tree.js`, opcionalmente `world.js`, `countries.js`, opcionalmente `mycountries.js`, `Photos/photos.js` y todas las fotos en un único archivo HTML independiente (`gedcom-lens_complete.html`). Útil para compartir fácilmente el visor del árbol genealógico.
* `download_photos.py`: Extrae todos los enlaces de fotos de un archivo GEDCOM y los descarga en el subdirectorio `Photos`.
* `ged_to_js.py`: Convierte un archivo GEDCOM (`family_tree.ged`) en un archivo JS (`family_tree.js`) que puede cargarse directamente en `gedcom-lens.html`.

### Instalar Pillow (para el redimensionamiento automático en `download_photos.py`)

Para que `download_photos.py` redimensione las fotos descargadas y aplique los rectángulos de recorte por defecto, se requiere **Pillow**. Sin Pillow, el script seguirá funcionando, pero guardará las imágenes sin redimensionar.

* **Windows 11 (Símbolo del sistema / PowerShell):**
  ```powershell
  python -m pip install --upgrade pip
  python -m pip install pillow
  ```

## Ejecutar pruebas

El directorio `tests/` contiene pruebas unitarias ligeras sin dependencias.

* **Pruebas de Python** (herramientas y paridad de claves de `i18n.js`):
  ```powershell
  python -m unittest discover -s tests -v
  ```
* **Pruebas de lógica JavaScript** (requiere Node.js 18+; opcional):
  ```powershell
  node --test tests/test_viewer_logic.mjs
  ```