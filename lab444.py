def main():
    tasks = {}

    n = int(input("num of tasks : "))

    for _ in range(n):
        name = input("\nenter task name : ")
        dep_count = int(input(f"how many dependencies for {name} ? "))

        dependencies = []
        for i in range(dep_count):
            dep = input(f"enter dependency {i+1} : ")
            dependencies.append(dep)

        tasks[name] = dependencies

    for task, deps in tasks.items():
        print(f"{task} -> {deps}")

    initial_tasks = [task for task, deps in tasks.items() if len(deps) == 0]

    if initial_tasks:
        for task in initial_tasks:
            print(task)
    else:
        print("none")

    completed = set()
    execution_order = []

    step = 1
    while len(completed) < len(tasks):
        progress = False

        for task, deps in tasks.items():
            if task not in completed and all(dep in completed for dep in deps):
                completed.add(task)
                execution_order.append(task)
                print(f"step {step}: {task}")
                step += 1
                progress = True

        if not progress:
            break

    if len(completed) == len(tasks):
        print("\nall of em completed")
    else:
        print("\nNone could be started")
        print("\nerr: circ. dep.")
        print("these can not be completed")
        for task in tasks:
            if task not in completed:
                print(task)


main()