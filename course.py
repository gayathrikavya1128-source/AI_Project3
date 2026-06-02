courses={
    "Python":["Programming","AI","Automation"],
    "JavaScript":["Web Development","React","Node.js"],
    "Machine Learning":["AI","Data Science","Statistics"],
    "web Development":["HTML","CSS","JavaScript"],
}
user_interests=input("Enter your interests (comma separated): ").split(",")

user_interests=[i.strip() for i in user_interests]

best_course=None
max_score=0
for course, skills in courses.items():
    score=len(set(user_interests) & set(skills))

    if score>max_score:
        max_score=score
        best_course=course

print("\nRecommended Course: ", best_course)
print("similarity score: ", max_score)