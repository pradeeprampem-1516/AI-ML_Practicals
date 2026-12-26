"""Practical 14: Recommend electives from student interests and skills."""

COURSES = {
    "Machine Learning": {"ai", "python", "maths"},
    "Web Development": {"web", "javascript", "design"},
    "Cyber Security": {"security", "networking", "linux"},
    "Data Analytics": {"data", "python", "statistics"},
    "Cloud Computing": {"cloud", "networking", "linux"},
}


def recommend(interests, top=3):
    interests = {i.strip().lower() for i in interests}
    scored = [(len(tags & interests), name) for name, tags in COURSES.items()]
    scored.sort(key=lambda s: (-s[0], s[1]))
    return [(name, score) for score, name in scored if score][:top]


if __name__ == "__main__":
    text = input("Enter interests/skills (comma separated): ")
    results = recommend(text.split(","))
    if results:
        for name, score in results:
            print(f"{name} (matched {score})")
    else:
        print("No matching elective found.")
