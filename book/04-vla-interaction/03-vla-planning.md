---
sidebar_position: 3
---

# Chapter 3: Planning: Understanding Instructions

With the ability to "see" its world through perception pipelines, our humanoid robot now needs to be able to "think" and "understand." This is where the **Language** component of VLA systems comes into play, primarily driven by Large Language Models (LLMs).

The goal of this planning phase is to take a human's high-level, often ambiguous, natural language instruction and convert it into a concrete, executable plan that the robot can follow.

## Task Decomposition

Human instructions are rarely given as a precise sequence of motor commands. If you tell a robot, "Make me a cup of coffee," it needs to infer a complex sequence of sub-tasks:
1.  Go to the coffee machine.
2.  Open the cabinet to get a mug.
3.  Place the mug under the dispenser.
4.  Press the brew button.
5.  Wait for brewing to finish.
6.  Add sugar/milk (if requested).
7.  Bring the coffee to you.

This process of breaking down a high-level goal into smaller, manageable sub-tasks is called **Task Decomposition**. LLMs are exceptionally good at this, thanks to their vast knowledge of human language and common-sense reasoning.

How an LLM might decompose a task:
-   **Identify Verbs and Nouns**: Extract key actions (e.g., "make," "get," "place," "bring") and objects (e.g., "coffee," "mug").
-   **Understand Relationships**: Infer the relationships between actions and objects (e.g., "mug" is the object of "get").
-   **Sequence Actions**: Determine the logical order of actions based on common sense and world knowledge.
-   **Identify Preconditions and Postconditions**: For "open cabinet," the precondition is "cabinet is closed," and the postcondition is "cabinet is open."

## The VLA Planning Loop

The planning process in a VLA system isn't always a one-shot process. It's often an iterative loop that involves interaction between the language model and the robot's current understanding of its environment.

Here's a conceptual VLA planning loop:

1.  **Receive Instruction**: A human provides a natural language instruction (e.g., "Put the book on the red table").
2.  **Initial Decomposition (LLM)**: The LLM processes the instruction and generates an initial sequence of high-level sub-tasks:
    -   `navigate_to(book)`
    -   `grasp(book)`
    -   `navigate_to(red_table)`
    -   `place_on(book, red_table)`
3.  **Perception Query**: The robot uses its vision system (as discussed in Chapter 2) to identify the `book` and the `red_table` in its current environment. It might return 3D coordinates for these objects.
4.  **Feasibility Check (Robot Skills)**: The decomposed sub-tasks are then checked against the robot's available skills and its current state. For example, can the robot `grasp` a `book` of that size? Is there an unobstructed path to the `red_table`?
5.  **Refinement/Re-plan (LLM + World Model)**:
    -   **Success**: If all sub-tasks are feasible, the plan is passed to the **Action** component for execution.
    -   **Failure**: If a sub-task is not feasible (e.g., the `red_table` is blocked, or the robot can't `grasp` the `book` from its current position), the robot reports this back to the LLM.
        -   The LLM can then re-plan (e.g., `navigate_around_obstacle(red_table)`)
        -   Or, the LLM can ask for clarification: "The red table is currently blocked. Would you like me to move the obstacle first, or should I look for a different table?"
        -   Or, it might decide to use a different skill: if it can't grasp the book with a pinch, maybe it can use a scooping motion.
6.  **Execute Action**: The refined, feasible sub-tasks are translated into low-level robot commands.

This iterative loop makes the robot much more robust and adaptive. It can handle unexpected situations and clarify ambiguities, moving beyond simple pre-programmed responses.

## Grounding Language in Perception

A crucial aspect of VLA planning is **grounding language in perception**. When the LLM hears "red table," it needs to link that abstract concept to the actual red table it perceives in its environment. This is achieved through:
-   **Object Referencing**: Using perception outputs (e.g., bounding boxes, 3D locations, object IDs) to associate linguistic labels with physical entities.
-   **Spatial Reasoning**: Understanding prepositions and spatial relationships ("on," "under," "next to") based on the robot's 3D understanding of its environment.

The combination of powerful LLMs with robust perception and robot control is what allows VLA systems to bridge the gap between human intent and robot action.

---
## Exercise: Convert a User Request into Sub-Tasks

This exercise will have you implement a conceptual task decomposition system using a Python script. You'll simulate an LLM's ability to break down a high-level command.

1.  **Create a Python Script**:
    -   Create a new Python script (e.g., `task_decomposer.py`) in your development environment.
2.  **Simulate LLM Functionality**:
    -   The script should define a function (e.g., `decompose_instruction(instruction)`) that takes a natural language string as input.
    -   Inside this function, use simple string matching and a dictionary of known actions/objects to simulate task decomposition. You can also use a list of predefined responses.
    -   For example, if the instruction contains "coffee", return sub-tasks related to coffee. If it contains "clean", return cleaning sub-tasks.
3.  **Example Instructions**:
    -   `"Make me a coffee"`
    -   `"Please put away these books"`
    -   `"Find my keys on the counter"`
    -   `"The robot should wait until the door is open"`
4.  **Implement the Decomposition Logic**:
    ```python
    def decompose_instruction(instruction):
        instruction = instruction.lower()
        sub_tasks = []

        if "coffee" in instruction or "brew" in instruction:
            sub_tasks.append("Go to coffee machine")
            sub_tasks.append("Get mug")
            sub_tasks.append("Place mug under dispenser")
            sub_tasks.append("Brew coffee")
            sub_tasks.append("Bring coffee")
        elif "put away" in instruction and "books" in instruction:
            sub_tasks.append("Locate books")
            sub_tasks.append("Grasp books")
            sub_tasks.append("Locate bookshelf")
            sub_tasks.append("Place books on bookshelf")
        elif "find" in instruction and "keys" in instruction:
            sub_tasks.append("Navigate to counter")
            sub_tasks.append("Scan counter for keys")
            sub_tasks.append("Report key location")
        elif "wait" in instruction and "door" in instruction and "open" in instruction:
            sub_tasks.append("Monitor door state")
            sub_tasks.append("Wait until door is open")
            sub_tasks.append("Proceed after door is open")
        else:
            sub_tasks.append(f"Cannot decompose '{instruction}'. Please simplify.")

        return sub_tasks

    if __name__ == "__main__":
        instructions = [
            "Make me a coffee",
            "Please put away these books",
            "Find my keys on the counter",
            "The robot should wait until the door is open",
            "Water the plants"
        ]

        for instr in instructions:
            print(f"Instruction: '{instr}'")
            tasks = decompose_instruction(instr)
            for i, task in enumerate(tasks):
                print(f"  {i+1}. {task}")
            print("-" * 30)
    ```
5.  **Run and Verify**: Execute your script and verify that it correctly breaks down the instructions into logical sub-tasks based on your simple rules.

This exercise provides a basic glimpse into how an LLM-powered system would approach complex task decomposition for a robot.
