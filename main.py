from fastapi import FastAPI
from database import engine
from product import models

from routers import product, seller, login



app = FastAPI(
    title="Products API",
    description = "Get the details for all products in our inventory",
    terms_of_service='http://www.google.com',
    contact={
        'name':'Suneendra',
        "website":"www.suneendraofficial.com",
        'email':'suneendrabsa@gmail.com'
    },
    license_info={
        'name':"Apache 2.0",
        "url":"http://www.google.com"
    },
    docs_url='/documentation'
)


models.Base.metadata.create_all(engine)


app.include_router(product.router)
app.include_router(seller.router)
app.include_router(login.router)