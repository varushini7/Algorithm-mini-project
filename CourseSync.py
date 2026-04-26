import random

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
slots = ["9-10", "10-11", "11-12", "1-2", "2-3", "3-4"]

POPULATION_SIZE = 100
GENERATIONS = 300
MUTATION_RATE = 0.1


def add_courses(course_data):
    while True:
        print("\nEnter Course Details")
        print("-" * 30)

        name = input("Enter course name: ").strip()
        faculty = input("Enter faculty name: ").strip()

        preferred_day = input(
            "Preferred day (Monday/Tuesday/Wednesday/Thursday/Friday): "
        ).strip()

        while preferred_day not in days:
            print("Invalid day! Try again.")
            preferred_day = input("Preferred day: ").strip()

        preferred_slot = input(
            "Preferred slot (9-10 / 10-11 / 11-12 / 1-2 / 2-3 / 3-4): "
        ).strip()

        while preferred_slot not in slots:
            print("Invalid slot! Try again.")
            preferred_slot = input("Preferred slot: ").strip()

        course_data.append({
            "name": name,
            "faculty": faculty,
            "preferred_day": preferred_day,
            "preferred_slot": preferred_slot
        })

        choice = input("\nDo you want to add another course? (yes/no): ").lower()

        if choice != "yes":
            break


def create_schedule(course_data):
    schedule = {}

    for course in course_data:
        name = course["name"]

        if random.random() < 0.7:
            day = course["preferred_day"]
            slot = course["preferred_slot"]
        else:
            day = random.choice(days)
            slot = random.choice(slots)

        schedule[name] = {
            "faculty": course["faculty"],
            "day": day,
            "slot": slot
        }

    return schedule


def fitness(schedule, course_data):
    penalty = 0
    course_names = list(schedule.keys())

    for i in range(len(course_names)):
        for j in range(i + 1, len(course_names)):
            c1 = schedule[course_names[i]]
            c2 = schedule[course_names[j]]

            if (
                c1["faculty"] == c2["faculty"]
                and c1["day"] == c2["day"]
                and c1["slot"] == c2["slot"]
            ):
                penalty += 10

    for course in course_data:
        name = course["name"]

        if schedule[name]["day"] != course["preferred_day"]:
            penalty += 2

        if schedule[name]["slot"] != course["preferred_slot"]:
            penalty += 2

    return 1 / (1 + penalty)


def selection(population, course_data):
    population.sort(key=lambda x: fitness(x, course_data), reverse=True)
    return population[:20]


def crossover(parent1, parent2):
    child = {}

    for course in parent1:
        if random.random() < 0.5:
            child[course] = parent1[course].copy()
        else:
            child[course] = parent2[course].copy()

    return child


def mutate(schedule):
    for course in schedule:
        if random.random() < MUTATION_RATE:
            schedule[course]["day"] = random.choice(days)
            schedule[course]["slot"] = random.choice(slots)

    return schedule


def genetic_algorithm(course_data):
    population = [create_schedule(course_data) for _ in range(POPULATION_SIZE)]

    best_schedule = None

    for generation in range(GENERATIONS):
        population.sort(
            key=lambda x: fitness(x, course_data),
            reverse=True
        )

        best_schedule = population[0]

        if fitness(best_schedule, course_data) == 1.0:
            print(f"\nPerfect schedule found in generation {generation + 1}")
            break

        selected = selection(population, course_data)
        new_population = selected.copy()

        while len(new_population) < POPULATION_SIZE:
            parent1 = random.choice(selected)
            parent2 = random.choice(selected)

            child = crossover(parent1, parent2)
            child = mutate(child)

            new_population.append(child)

        population = new_population

    return best_schedule


def print_schedule(schedule):
    print("\n" + "=" * 70)
    print("CourseSync - Optimized Timetable")
    print("=" * 70)
    print(f"{'Course':25}{'Faculty':20}{'Day':15}{'Slot':10}")
    print("-" * 70)

    for course, details in schedule.items():
        print(
            f"{course:25}"
            f"{details['faculty']:20}"
            f"{details['day']:15}"
            f"{details['slot']:10}"
        )

    print("=" * 70)


def main():
    course_data = []

    while True:
        add_courses(course_data)

        if len(course_data) == 0:
            print("No courses added.")
        else:
            best = genetic_algorithm(course_data)
            print_schedule(best)

        exit_choice = input("\nDo you want to exit? (yes/no): ").lower()

        if exit_choice == "yes":
            print("\nThank you for using CourseSync!")
            break
        else:
            print("\nYou can add more courses...")


main()