from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def read_root():
    return {"Hello":"World"}


# Get all skills added
@app.get("/skills")
def get_skills():
    return {"skills": ["Python", "JavaScript", "Java", "C++"]}

# Get a specific skill by name
@app.get("/skills/{skill_name}")
def get_skill(skill_name: str):
    skills = ["Python", "JavaScript", "Java", "C++"]
    if skill_name in skills:
        return {"skill": skill_name}
    else:
        return {"error": "Skill not found"}