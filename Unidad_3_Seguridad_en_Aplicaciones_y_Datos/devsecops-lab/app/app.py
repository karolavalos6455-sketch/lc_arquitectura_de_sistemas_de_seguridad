# ══ ETAPA 1: SAST con Semgrep ══
sast:
name: 'SAST - Semgrep'
runs-on: ubuntu-latest
steps:
- name: Checkout codigo
uses: actions/checkout@v4
- name: Instalar Semgrep
run: pip install semgrep
- name: Ejecutar analisis SAST
run: |
semgrep --config p/python \
--config p/owasp-top-ten \
--config p/secrets \
--config p/sql-injection \

--error \
--json \
--output=semgrep-results.json \

Unidad_3_Seguridad_en_Aplicaciones_y_Datos/devsecops-lab/app/ ||
true
semgrep --config p/python \
--config p/owasp-top-ten \
--config p/secrets \
--config p/sql-injection \

Unidad_3_Seguridad_en_Aplicaciones_y_Datos/devsecops-lab/app/
- name: Guardar resultados SAST
uses: actions/upload-artifact@v4
if: always()
with:
name: semgrep-results
path: semgrep-results.json
# ══ ETAPA 2: Analisis de dependencias ══
sca:
name: 'SCA - pip-audit'
runs-on: ubuntu-latest
steps:
- name: Checkout codigo
uses: actions/checkout@v4
# ══ ETAPA 1: SAST con Semgrep ══
sast:
name: 'SAST - Semgrep'
runs-on: ubuntu-latest
steps:
- name: Checkout codigo
uses: actions/checkout@v4
- name: Instalar Semgrep
run: pip install semgrep
- name: Ejecutar analisis SAST
run: |
semgrep --config p/python \
--config p/owasp-top-ten \
--config p/secrets \
--config p/sql-injection \

--error \
--json \
--output=semgrep-results.json \

Unidad_3_Seguridad_en_Aplicaciones_y_Datos/devsecops-lab/app/ ||
true
semgrep --config p/python \
--config p/owasp-top-ten \
--config p/secrets \
--config p/sql-injection \

Unidad_3_Seguridad_en_Aplicaciones_y_Datos/devsecops-lab/app/
- name: Guardar resultados SAST
uses: actions/upload-artifact@v4
if: always()
with:
name: semgrep-results
path: semgrep-results.json
# ══ ETAPA 2: Analisis de dependencias ══
sca:
name: 'SCA - pip-audit'
runs-on: ubuntu-latest
steps:
- name: Checkout codigo
uses: actions/checkout@v4
