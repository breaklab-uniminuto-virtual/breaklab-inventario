# BREAKLAB · Gemelo 01 — Inventario bajo vigilancia

Errores que enseñan. Código que transforma. | Fallamos con propósito.

Laboratorio de software, sin dependencias externas ni datos reales. La API calcula una reserva independiente por solicitud; no persiste ni modifica inventario real. El repositorio inicial contiene una versión sana y pruebas de regresión. El moderador introduce un fallo en una rama de reto.

## Ejecutar localmente (Windows PowerShell, Python 3.12 recomendado)
Abre la terminal dentro de esta carpeta. Solo lectura/pruebas y servidor local temporal; no instala paquetes.

```powershell
& {
    python --version
    python -m unittest discover -s tests -v
    if ($LASTEXITCODE -ne 0) { throw 'Pruebas no superadas' }
    python app.py
}
```

Abre http://127.0.0.1:8000/ y prueba los tres botones. Ctrl+C detiene el servidor.

## Ejecutar en Codespaces (terminal Bash)
En GitHub: selecciona la rama indicada por el moderador → Code → Codespaces → Create codespace. Usa la máquina más pequeña disponible y revisa cuota. Mantén el puerto privado. En la raíz del repositorio:

```bash
bash <<'BASH'
set -eu
python --version
python -m unittest discover -s tests -v || echo 'Hay pruebas fallidas: revisa la evidencia.'
python app.py --host 0.0.0.0 --port 8000
BASH
```

Abre el puerto 8000 desde la pestaña Ports. Detén el servidor con Ctrl+C y el codespace desde https://github.com/codespaces al finalizar. Detener el codespace no elimina su almacenamiento. Antes de eliminarlo, guarda/push tus cambios.

## Contrato y misión

| Stock | Cantidad | HTTP esperado | Resultado |
|---:|---:|---:|---|
| 10 | 3 | 200 | restante 7 |
| 10 | 10 | 200 | restante 0 |
| 10 | 11 | 409 | stock insuficiente |
| 10 | 0 | 400 | datos inválidos |

1. Reproduce el caso fallido en la web y en `python -m unittest discover -s tests -v`.
2. Formula una hipótesis antes de editar. Identifica qué regla del contrato se viola.
3. Trabaja en una rama `reto/equipo-N` basada en la rama de incidente (o según el moderador). Conserva las pruebas existentes; no cambies sus expectativas para hacerlas pasar.
4. Corrige, ejecuta pruebas, confirma cambios y haz push. Si colaboras por fork, abre PR al repo del moderador desde tu fork; verifica que el moderador apruebe la ejecución si GitHub lo solicita.
5. El moderador y los Arquitectos contrastan código y evidencia. Registra el caso en `docs/catalogo-fallos.md`; publica enlace a issue/PR y runs.

## Automatización
`.github/workflows/ci.yml` ejecuta exactamente la suite local con Python 3.12 en un runner Linux ante push a `main` o `reto/**`, ante PR a `main` o por ejecución manual. No despliega ni escribe en el repositorio. Un run rojo no bloquea por sí solo el merge: configura la regla de protección de `main` si tu plan lo permite.

## Seguridad y alcance
No ejecutar en producción, no publicar puertos, no utilizar datos personales o secretos. La aplicación usa el servidor HTTP de desarrollo de Python. GitHub Actions y Codespaces están sujetos a disponibilidad, políticas y cuotas de la cuenta.
