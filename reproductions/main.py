from typing import Annotated

from fastapi import FastAPI, Depends

app = FastAPI()


async def get_thing(thing_id: int):
    return {"thing_id": thing_id}


ThingDep = Annotated[dict, Depends(get_thing)]


# This is considered wrong by FAST003
@app.get("annotated/{thing_id}")
async def get_thing_endpoint(thing: ThingDep):
    return thing


# This is considered fine by FAST003
@app.get("depends/{thing_id}")
async def get_thing_endpoint(thing=Depends(get_thing)):
    return thing
