# fastapi-template

A template for FastAPI.

The FastAPI template provides a clean and structured architecture following the MVC pattern.

fastapi-template/
├── app/
│ ├── api/
│ │ ├── v1/  
│ │ │ └── user_controller.py  
│ │ └── router.py
│ ├── common/
│ │ ├── exception.py
│ │ ├── exception_handler.py
│ │ ├── logger.py
│ │ └── response.py
│ ├── core/
│ │ ├── config.py
│ │ ├── database.py
│ │ └── security.py
│ ├── models/
│ │ └── user_model.py
│ ├── repository/  
│ │ └── user_repository.py
│ ├── schemas/  
│ │ └── user_schema.py
│ ├── service/  
│ │ └── user_service.py
│ ├── utils/
│ │ └── jwt_util.py
│ └── main.py
├── config/
│ ├── dev.yaml
│ └── prod.yaml
├── README.md
└── run.py
