# NAMASTE ↔ ICD-11 Integration Service

This service integrates **NAMASTE Traditional Medicine Codes** with **ICD-11 (TM2)** for Indian EMR/EHR systems.

---

## 🚀 Quick Deploy

### Railway
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/new?repo=https://github.com/YOUR_GITHUB_USERNAME/namaste-icd11-service)

### Render
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/YOUR_GITHUB_USERNAME/namaste-icd11-service)

---

## 📂 Project Structure
```
namaste-icd11-service/
├─ service/
│  ├─ app.py
│  ├─ requirements.txt
│  ├─ mappings.csv.sample
│  └─ Dockerfile
├─ docker-compose.yml
├─ README.md
```

## 🔧 Local Development
```bash
cd service
pip install -r requirements.txt
uvicorn app:app --reload
```

Access API at: [http://localhost:8000/docs](http://localhost:8000/docs)
