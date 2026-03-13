import uuid

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dataTypes import *

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
)

@app.get("/get_data")
def get_data():
    return {
        "planSteps": [
            {
                "title": "Day 1",
                "contest": {
                    "title": "IOI 2019 Day 1",
                    "link": "https://oj.uz/problems/source/ioi2019day1",
                    "problems": [
                        {
                            "name": "shoes",
                            "title": "Arranging Shoes",
                            "link": "https://oj.uz/problem/view/IOI19_shoes",
                            "solvingStatus": {"points": 100, "submissions": 2},
                            "upsolvingStatus": {"points": 100, "submissions": 2},
                        },
                        {
                            "name": "split",
                            "title": "Split the Attractions",
                            "link": "https://oj.uz/problem/view/IOI19_split",
                            "solvingStatus": {"points": 30, "submissions": 1},
                            "upsolvingStatus": {"points": 30, "submissions": 1},
                        },
                        {
                            "name": "rect",
                            "title": "Rectangles",
                            "link": "https://oj.uz/problem/view/IOI19_rect",
                            "solvingStatus": {"points": 50, "submissions": 3},
                            "upsolvingStatus": {"points": 100, "submissions": 4},
                        },
                    ],
                },
                "attachments": {
                    "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
                },
            },
            {
                "title": "Day 2",
                "contest": {
                    "title": "IOI 2019 Day 2",
                    "link": "https://oj.uz/problems/source/ioi2019day2",
                    "problems": [
                        {
                            "name": "line",
                            "title": "Broken Line",
                            "link": "https://oj.uz/problem/view/IOI19_line",
                            "isOptimization": True,
                            "solvingStatus": {"points": 79.23, "submissions": 2},
                            "upsolvingStatus": {"points": 100, "submissions": 2},
                        },
                        {
                            "name": "vision",
                            "title": "Vision Program",
                            "link": "https://oj.uz/problem/view/IOI19_vision",
                            "solvingStatus": {"points": 0, "submissions": 0},
                            "upsolvingStatus": {"points": 30, "submissions": 1},
                        },
                        {
                            "name": "walk",
                            "title": "Sky Walking",
                            "link": "https://oj.uz/problem/view/IOI19_walk",
                            "solvingStatus": {"points": 100, "submissions": 3},
                            "upsolvingStatus": {"points": 100, "submissions": 4},
                        },
                    ],
                },
                "attachments": {
                    "id": "9b2d5e8a-1c3f-4d7e-8a9b-2c3d4e5f6a7b"
                },
            },
            {
                "title": "Day 3",
                "contest": {
                    "title": "IOI 2020 Day 1",
                    "link": "https://oj.uz/problems/source/ioi2020day1",
                    "problems": [],
                },
                "attachments": {
                    "id": "3e4f5a6b-7c8d-9e0f-1a2b-3c4d5e6f7a8b"
                },
            },
            {
                "title": "Day 4",
                "contest": {
                    "title": "IOI 2020 Day 2",
                    "link": "https://oj.uz/problems/source/ioi2020day2",
                    "problems": [],
                },
                "attachments": {
                    "id": "1a2b3c4d-5e6f-7a8b-9c0d-1e2f3a4b5c6d"
                },
            },
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
