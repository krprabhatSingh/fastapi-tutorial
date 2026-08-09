from fastapi import FastAPI
from ch_01.index import router as index

app = FastAPI()

# include_router as a plug-and-play connector.

"""
include_router tells 
Hey app, go take all the routes registered inside this 
router object and attach them to the main application.

"""
app.include_router(index)





