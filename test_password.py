from app.core.security import verify_password

hashed = "$2b$12$VGo2bljnyhhmqOs4fmvc.uLuIF.xDt6v/JpN7gDCRBEbsTpCpuBQC"

print(verify_password("123456", hashed))