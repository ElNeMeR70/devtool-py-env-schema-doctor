# devtool-py-env-schema-doctor — DotEnv Schema Validator, Secret Leak Scanner & K8s Exporter

> Audits .env files against .env.example, detects hardcoded API keys/high-entropy secrets, masks sensitive values, and exports Kubernetes ConfigMaps/Secrets.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Audits .env files against .env.example, detects hardcoded API keys/high-entropy secrets, masks sensitive values, and exports Kubernetes ConfigMaps/Secrets.

**AR (مدقق ملفات البيئة .env وكاشف تسريب المفاتيح السرية):** يدقق ملفات .env مقارنة بـ .env.example، ويكشف تسرب مفاتيح API السرية، ويولّد ملفات Kubernetes ConfigMap تلقائياً.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-env-schema-doctor.git
cd devtool-py-env-schema-doctor
python core.py --env .env --example .env.example
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-env-schema-doctor)
