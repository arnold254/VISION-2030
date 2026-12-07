


VISION 2030 is a web-based application built using Python and FastAPI.

The project currently includes login and user registration pages. Backend development is ongoing.


- Python
- FastAPI
- HTML5
- CSS3
- Jinja2
- Git and GitHub


```text
vision2030/
│
├── app.py
├── README.md
├── .gitignore
│
└── templates/
    ├── index.html
    └── register.html
```


- Login page
- User registration page
- FastAPI backend
- HTML form integration (under development)




```bash
git clone https://github.com/arnold254/VISION-2030.git
```

```bash
cd VISION-2030
```

```bash
python3 -m venv venv
```



```bash
source venv/bin/activate
```


```bash
pip install "fastapi[standard]" jinja2
```



```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```



http://127.0.0.1:8000



Currently under development. More functionality, including database integration and user authentication, will be added in future updates.



VISION 2030