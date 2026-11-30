# Guía paso a paso: actualizar la base de datos de museos del portal RNMU

**Para:** la persona de la coordinación encargada de mantener el directorio de https://rnmu.org
**Tiempo:** preparación del computador, una sola vez (unos 30 minutos). Cada actualización posterior, unos 10 minutos.
**Conocimientos necesarios:** usar Excel y copiar y pegar comandos. No hay que programar.

---

## Antes de empezar: las 3 reglas de privacidad

1. 🔒 **La matriz de Excel nunca se sube a internet.** Contiene nombres, teléfonos y correos personales. Vive solo en la carpeta `data-raw/` de su computador, que el proyecto tiene bloqueada para que Git no la suba.
2. 🛡️ **No se publica nada que no haya pasado el filtro.** El filtro de privacidad (paso 3) solo deja salir 12 datos institucionales de cada museo y descarta los correos con nombres de personas.
3. 🚫 **Si en algún momento ve un archivo `.csv` o `.xlsx` en la lista de cambios por publicar, deténgase.** No publique y pida apoyo técnico.

---

## Parte A. Preparar el computador (una sola vez)

| # | Qué hacer | Cómo comprobar que quedó bien |
|---|---|---|
| A1 | Instalar **Python 3** desde https://www.python.org/downloads/. En la primera pantalla del instalador, marque la casilla **"Add python.exe to PATH"**. | En el paso A5, el comando `python --version` muestra un número de versión. |
| A2 | Instalar **GitHub Desktop** desde https://desktop.github.com/ e iniciar sesión con la cuenta de GitHub que tiene permiso de escritura sobre el repositorio del portal. | Su nombre de usuario aparece en *File → Options → Accounts*. |
| A3 | En GitHub Desktop: *File → Clone repository* → pestaña *URL* → pegar `https://github.com/Stephanos333/Red-Nacional-de-Museos-Universitarios` → elegir una carpeta local → *Clone*. | Aparece el repositorio en la parte superior izquierda. |
| A4 | Dentro de la carpeta clonada, crear una carpeta llamada exactamente **`data-raw`**. | La carpeta existe junto a `src`, `scripts` y `docs`. |
| A5 | En GitHub Desktop: *Repository → Open in Command Prompt*. Se abre una ventana negra ubicada en la carpeta del proyecto. Escriba `python --version` y pulse Enter. | Responde algo como `Python 3.12.x`. |

> 💡 Si GitHub Desktop no muestra la opción "Open in Command Prompt", abra la carpeta del proyecto en el Explorador de archivos, escriba `cmd` en la barra de direcciones y pulse Enter.

---

## Parte B. Actualizar la base (cada vez que haya cambios)

### Paso 1. Traer la última versión del portal

En GitHub Desktop, pulse **Fetch origin** y, si aparece, **Pull origin**.

Así evita trabajar sobre una versión vieja si otra persona hizo cambios.

### Paso 2. Exportar la matriz desde Excel

1. Abra la matriz consolidada de museos en Excel.
2. Deje **activa la hoja** que contiene la tabla de museos. Excel solo guarda en CSV la hoja que está abierta.
3. Revise que la **primera fila** conserve los nombres de columna originales, sin cambiarlos. El filtro necesita estas columnas, escritas exactamente así:

   | | | |
   |---|---|---|
   | ID consolidado | Museo / entidad cultural | Universidad / IES |
   | Naturaleza jurídica | Departamento | Ciudad / municipio |
   | Dirección | Colección / tipología | Estado / atención al público |
   | Registro SIMCO | Página web | Correo electrónico |

   Las demás columnas de la matriz pueden seguir ahí: el filtro las ignora. Las columnas de director y enlace se usan solo para detectar correos con nombres de personas, y nunca se publican.

4. Revise que **cada museo tenga un `ID consolidado` numérico y único**. Un museo nuevo recibe el siguiente número disponible. No reutilice el ID de un museo eliminado.
5. *Archivo → Guardar como* → tipo **"CSV UTF-8 (delimitado por comas) (\*.csv)"**.
6. Nombre del archivo, exactamente: **`Base_consolidada_museos_universitarios_octubre_2026.csv`**. El nombre es fijo aunque cambie el mes.
7. Ubicación: la carpeta **`data-raw`** del proyecto. Si Excel pregunta si desea reemplazar el archivo, responda **Sí**. Si avisa que se perderán funciones del libro, responda **Sí / Mantener formato actual**.

> 🗂️ **Copia de respaldo:** antes de reemplazar el archivo, guarde una copia del anterior con la fecha en el nombre, por ejemplo en `data-raw/historico/`. Esa carpeta también está bloqueada para Git. Guarde además una copia en el Drive privado de la coordinación.

### Paso 3. Ejecutar el filtro de privacidad

En la ventana negra (*Repository → Open in Command Prompt*), copie y pegue este comando y pulse Enter:

```
python scripts\limpiar_base.py
```

**Si todo salió bien**, verá un mensaje como este:

```
[ETL ÉXITO] 94 museos, 38 IES, 1 entidad(es) aliada(s), 18 departamentos.
[ETL ÉXITO] Correos publicados: 68 buzones genéricos; 26 registros quedan con correoInstitucional = null.
[ETL VALIDACIÓN] validar_json: todas las reglas superadas.
```

Revise que las cifras tengan sentido: si agregó 3 museos, el total debe haber subido en 3.

**Si aparece `[ETL ERROR]`**, el filtro **no modificó nada** y el portal sigue igual. Busque el mensaje en la tabla de la Parte C, corrija la matriz y repita los pasos 2 y 3.

### Paso 4. Revisar los cambios antes de publicar

Vuelva a GitHub Desktop. En la columna izquierda deben aparecer **solo** estos archivos:

- `src/data/museos.json` (el directorio de museos)
- `src/data/stats.json` (las cifras de la portada)

Haga clic en cada uno para ver qué cambió: en verde lo nuevo, en rojo lo anterior. Compruebe que los cambios son los que esperaba.

> 🚫 Si en la lista aparece cualquier archivo `.csv`, `.xlsx` o algo dentro de `data-raw`, **no continúe** y pida apoyo técnico.

### Paso 5. Publicar

1. En GitHub Desktop, abajo a la izquierda, escriba un resumen del cambio. Ejemplo: `Actualiza directorio: 3 museos nuevos de Antioquia`.
2. Pulse **Commit to main**.
3. Pulse **Push origin**.

### Paso 6. Confirmar que el portal se actualizó

1. Entre a https://github.com/Stephanos333/Red-Nacional-de-Museos-Universitarios/actions.
2. Espere a que la publicación más reciente muestre un ✅ verde. Tarda entre 2 y 5 minutos.
3. Abra https://rnmu.org/directorio/ y recargue con **Ctrl + F5**. Busque uno de los museos que cambió.

Si la publicación muestra una ❌ roja, el portal **sigue mostrando la versión anterior**: nada se rompe para los visitantes. Haga clic en la ejecución fallida, busque el paso marcado en rojo y pida apoyo técnico con una captura de pantalla.

---

## Parte C. Mensajes de error frecuentes y cómo resolverlos

| Mensaje | Qué significa | Qué hacer |
|---|---|---|
| `No se encontró el archivo de datos crudos` | El CSV no está en `data-raw` o tiene otro nombre. | Revise el nombre exacto y la carpeta (paso 2). |
| `Faltan columnas obligatorias o cambiaron de nombre: '...'` | Una columna de la primera fila se borró o se renombró. | Restaure el nombre exacto de la columna indicada. |
| `Fila N: 'ID consolidado' debe ser un número entero` | Esa fila de Excel tiene el ID vacío o con letras. | Asigne un número único al museo de esa fila. |
| `id X aparece 2 veces` | Dos museos comparten el mismo ID. | Asigne un número nuevo a uno de ellos. |
| `Fila N: Universidad sin mapeo canónico: '...'` | Aparece una universidad que el filtro todavía no conoce. | Ver la Parte D, punto 1. |
| `la ciudad '...' no pertenece a '...'` | La ciudad y el departamento de un museo no coinciden. | Corrija la ciudad o el departamento en la matriz. |
| `No se pudo leer el archivo` | El archivo no se guardó como CSV de texto. | Repita el paso 2, eligiendo el tipo "CSV UTF-8". |
| `'python' no se reconoce como un comando` | Python no quedó en el PATH. | Reinstale Python marcando "Add python.exe to PATH" (paso A1). |

---

## Parte D. Casos especiales

### 1. Una universidad nueva

El filtro unifica las variantes de cada nombre ("UPTC", "Universidad Pedagógica y Tecnológica de Colombia UPTC"…) en un nombre oficial único. Cuando llega una institución nueva, hay que enseñarle su nombre una vez:

1. Abra `scripts/limpiar_base.py` con el Bloc de notas.
2. Busque la lista `UNIVERSIDAD_CANONICA`.
3. Copie una línea existente y adáptela, antes de la línea final `]`. Ejemplo:

   ```
   (r"^universidad del sinu", "Universidad del Sinú"),
   ```

   - **Primera parte, entre comillas tras la `r`:** el comienzo del nombre como está en la matriz, en minúsculas y **sin tildes**, precedido de `^`.
   - **Segunda parte:** el nombre oficial que se mostrará en el portal, con tildes y mayúsculas.
4. Guarde y repita el paso 3. El archivo modificado aparecerá en GitHub Desktop junto con los datos: es correcto publicarlo.

Si la entidad **no es una institución de educación superior** (una fundación, una corporación), agréguela además a la lista `NON_IES` de `scripts/rnmu_rules.py`. Así no se cuenta entre las universidades de la portada.

### 2. Un museo nuevo que no muestra correo

El filtro solo publica buzones genéricos (`museo@…`, `cultura@…`, `herbario@…`). Si un correo tiene el nombre de una persona o es de Gmail o Hotmail, queda vacío a propósito. Lo correcto es pedirle al museo un buzón institucional y escribirlo en la columna `Correo electrónico` de la matriz.

Si el museo entregó un buzón genérico que el filtro no reconoce (por ejemplo `latitud@udistrital.edu.co`, que es la marca del museo):

1. Confirme con el museo que **no es el correo de una persona**.
2. Abra `scripts/rnmu_rules.py`, busque `MAILBOX_ALLOWLIST` y agregue una línea con el correo entre comillas, seguida de una coma y un comentario con el nombre del museo:

   ```
   "latitud@udistrital.edu.co",      # Museo Interactivo Geoespacial
   ```

3. Repita el paso 3.

> 🔒 **Nunca escriba en estos archivos nombres de personas, teléfonos ni correos personales.** Son públicos.

### 3. Retirar un museo del directorio

Elimine su fila de la matriz y repita los pasos 2 a 6. No reutilice su ID para otro museo.

### 4. Deshacer una publicación

En GitHub Desktop: pestaña **History** → clic derecho sobre la publicación → **Revert changes in commit** → **Push origin**. En pocos minutos el portal vuelve a la versión anterior.

---

## Lista de verificación rápida

- [ ] Hice **Fetch / Pull** en GitHub Desktop.
- [ ] Guardé una copia de respaldo del CSV anterior.
- [ ] Exporté la hoja correcta como **CSV UTF-8**, con el nombre exacto, en `data-raw`.
- [ ] El filtro terminó con `[ETL ÉXITO]` y las cifras tienen sentido.
- [ ] En GitHub Desktop solo cambiaron `museos.json` y `stats.json` (y, si correspondía, un archivo de `scripts`).
- [ ] **Ningún** `.csv` o `.xlsx` aparece en la lista de cambios.
- [ ] Hice **Commit** y **Push**.
- [ ] La publicación en *Actions* terminó en ✅ y el cambio se ve en https://rnmu.org.
