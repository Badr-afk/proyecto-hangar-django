# ✈️ Hangar Privado - Gestión de Aviones de Lujo

![Estado del Proyecto](https://img.shields.io/badge/Estado-Terminado-success) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Django](https://img.shields.io/badge/Django-5.0-green)

Este proyecto es una aplicación web desarrollada con **Django** para la gestión integral de un depósito de aviones privados de alto standing. El sistema permite a los propietarios gestionar su flota en tiempo real y solicitar servicios de mantenimiento, garantizando la privacidad y la integridad de los datos mediante reglas de negocio estrictas.

---

## 📸 Vistazo Rápido

El diseño ha sido personalizado con una estética **"Dark Luxury"** sin utilizar frameworks externos, usando CSS puro para una experiencia visual exclusiva.

![Pantalla de Login](screenshots/login.png)
*(Interfaz de acceso seguro con diseño personalizado)*

---

## 🚀 Funcionalidades Principales

### 1. Gestión de Flota (CRUD)
Cada usuario tiene un panel privado. Gracias al sistema de autenticación de Django, **Elon Musk solo puede ver y editar sus aviones**, manteniendo sus datos aislados de otros clientes.

![Dashboard del Usuario](screenshots/dashboard.png)

### 2. Regla de Negocio (Business Logic)
Para cumplir con los requisitos de validación en el backend, el sistema impide operaciones ilógicas.

> **Regla:** *"No se puede programar mantenimiento si el avión está en vuelo."*

Si un usuario intenta asignar servicios a una aeronave activa, el sistema bloquea la transacción y muestra un error:

![Error de Validación](screenshots/error.png)

### 3. Panel de Administración
Los superusuarios tienen acceso total a la base de datos relacional para gestionar usuarios, servicios y auditoría.

![Panel Admin](screenshots/admin.png)

---

## 🛠️ Instalación y Ejecución

Sigue estos pasos para probar el proyecto en local:

1.  **Clonar el repositorio y entrar en la carpeta:**
    ```bash
    git clone <tu-repositorio>
    cd deposito_aviones
    ```

2.  **Activar entorno virtual e instalar dependencias:**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate
    pip install django
    ```

3.  **Ejecutar migraciones y servidor:**
    ```bash
    python manage.py migrate
    python manage.py runserver
    ```

4.  **Acceder al navegador:**
    Visita `http://127.0.0.1:8000/`

---

## 🔑 Credenciales de Prueba

Se han configurado dos usuarios para demostrar los diferentes roles y permisos:

| Rol | Usuario | Contraseña | Acceso |
| :--- | :--- | :--- | :--- |
| **Super Admin** | `admin` | `123456789` | Acceso total al backend `/admin` y gestión de tablas. |
| **Cliente VIP** | `Elon_Musk` | `tesla123` | Acceso restringido solo a sus propios aviones. |

---

## ⚙️ Arquitectura Técnica

El proyecto utiliza la arquitectura MVT (Modelo-Vista-Template) de Django.

* **Modelos:** 3 tablas relacionadas (Avion, Servicio, OrdenTrabajo) usando `ForeignKey` y `ManyToManyField`.
* **Vistas:** Controladores basados en funciones con decoradores `@login_required`.
* **Templates:** HTML5 + CSS3 (Variables CSS, Flexbox y Glassmorphism).