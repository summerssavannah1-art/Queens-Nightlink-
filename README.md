
# Queen's NightLink 🍺
### Kingston's Late-Night Shuttle

**Good nights out. Safer rides home.**

## Chosen Problem

Queen's NightLink is a proposed late-night shuttle prioritization tool designed to help students get between venues and home safely after a night out. 

Have you ever been the person in your friend group who lives farther away and feels hesitant to join a night out because getting home means walking alone at night? Have you been encouraged to "just take an Uber!", knowing full well that means spending 20 dollars you can't afford? This is an incredibly common narrative at Queen's University.

This is a familiar concern for many Queen's University students. When rideshare services are too expensive, students may feel they have little choice but to walk home alone, often through poorly lit public spaces. These concerns can be particularly significant for women, who often feel more vulnerable travelling alone at night. Additionally, Kingston's winter conditions can make walking less appealing and discourage students from participating in social activities. This shuttle service provides a free and safe alternative to walking alone at night and aims to keep student quality of life high throughout the year.

By identifying the locations with the highest estimated demand, the Queen's NightLink demonstrates how a shuttle could prioritize stops to serve more students. Its broader goal is to make getting home more accessible, encourage social participation, and contribute to a safer and more inclusive campus experience.

The application ranks student housing and nightlife locations according to their estimated crowd sizes, helping identify where additional shuttle service may be most useful.

## Chosen Algorithm: Quick Sort

I chose Quick Sort because the shuttle stop ranking problem involves organizing locations according to their estimated crowd sizes, allowing stops with potentially higher demand to be prioritized. Quick Sort is well suited to this task because it efficiently organizes numerical values without requiring the original data to be in any particular order.

My implementation uses the middle element's crowd estimate as the pivot. It then divides the stops into three groups: those with higher crowd estimates, those with equal estimates, and those with lower estimates. The algorithm recursively sorts the higher and lower groups before combining them, placing the highest-demand stops first:

- **Higher:** Locations with larger crowd estimates than the pivot.
- **Equal:** Locations with crowd estimates equal to the pivot.
- **Lower:** Locations with smaller crowd estimates than the pivot.

Using three groups also allows the algorithm to handle stops with identical crowd estimates without repeatedly separating equal values. The middle-element pivot makes the partitioning process straightforward to demonstrate visually.

Quick Sort has an average time complexity of O(n log n), although its worst-case time complexity is O(n²). It does not require pre-sorted input. For this application, each stop is represented by a name and a numerical crowd estimate, and the algorithm compares the crowd estimates while keeping each stop associated with its name.

The user can follow the sorting process through the visual simulation, which displays the selected pivot and the higher, equal, and lower partitions before showing the final ranking. The resulting order can help identify which locations may need shuttle service first. However, crowd estimates are only a proxy for potential demand; the algorithm does not account for actual ride requests, shuttle capacity, or travel distances.

## Testing & Verification

I tested the application using different inputs and edge cases to check that Quick Sort produced the expected descending order and that the visual simulation could handle different list sizes.

| Test | What was tested | Expected behaviour | Result |
|---|---|---|---|
| Typical dataset | Five stops with different crowd estimates | Stops are ranked from highest to lowest crowd estimate. | Passed |
| Different input order | Stops entered in a different order | The final ranking is still in descending order. | Passed |
| Empty input | An empty list of stops | The application handles the absence of data without attempting to sort nonexistent stops. | Passed |
| Single-item input | A list containing one stop | The stop is returned unchanged. | Passed |
| Equal crowd estimates | Stops with matching crowd estimates | Stops with equal values are grouped together in the sorting process. | Passed |

### Example Run

**Input:**
- Overtime — 4
- Grizzly Grill — 42
- Stauffer — 21
- West Campus — 17
- The Toucan — 23

**Expected and actual output:**

1. Grizzly Grill — 42
2. The Toucan — 23
3. Stauffer — 21
4. West Campus — 17
5. Overtime — 4

The application successfully produced the correct descending ranking. The visual simulation also displayed the partitioning process, recursive sorting steps, and final result.

## Demo

The application is deployed and accessible through the Render link below.

**Live Application:** [Launch Queen's NightLink](https://queens-nightlink.onrender.com)

### Main Application Interface

![Queen's NightLink Main App Interface](https://github.com/summerssavannah1-art/Queens-Nightlink-/blob/main/screenshots/Screenshot%202026-12-13%20at%205.03.49%E2%80%AFPM.png)

### Quick Sort Step-by-Step Walkthrough

[Watch the Queen's NightLink Quick Sort Demonstration](https://github.com/summerssavannah1-art/Queens-Nightlink-/blob/main/screenshots/Video%20of%20Queens%20Nightlink%20App.mov)

### Final Ranked Shuttle Stops

![Queen's NightLink Final Rank](https://github.com/summerssavannah1-art/Queens-Nightlink-/blob/main/screenshots/Screenshot%202026-12-13%20at%205.09.40%E2%80%AFPM.png)

The screenshots demonstrate how users can enter locations, follow the partitioning process, and view the final ranking.

## Problem Breakdown & Computational Thinking

### Problem Statement

The objective is to prioritize Kingston nightlife locations for additional late-night shuttle service using estimated crowd sizes as an indicator of potential demand.

The application simplifies this decision by ranking locations from the largest estimated crowd to the smallest. It does not measure actual ride requests, determine shuttle capacity, or calculate the most efficient route.

### 1. Decomposition

The problem was divided into smaller tasks:

1. **Collect location data:** Allow users to enter or edit the names of bars and their estimated crowd sizes.
2. **Prepare the data:** Convert the input into a list of tuples, with each tuple containing a location name and its estimated crowd count.
3. **Select a pivot:** Choose the crowd count of the middle item in the current list.
4. **Partition the locations:** Compare each location's crowd count with the pivot and divide the locations into higher, equal, and lower groups.
5. **Recursively sort the partitions:** Apply Quick Sort to the higher and lower groups until each partition contains fewer than two items.
6. **Combine the results:** Place the sorted higher group before the equal group, followed by the sorted lower group.
7. **Display the results:** Present the final ranking and allow users to follow the sorting process step by step.

### 2. Pattern Recognition

The same comparison and partitioning process is repeated throughout Quick Sort.

For each partition, the algorithm:

- Selects a pivot based on a location's crowd count.
- Compares the other crowd counts against the pivot.
- Places each location into the higher, equal, or lower group.
- Repeats the process on the higher and lower groups.

This repeated structure allows the original sorting problem to be divided into progressively smaller tasks.

The algorithm also accounts for locations with identical crowd estimates by placing them in the same equal group rather than repeatedly sorting them into separate partitions.

### 3. Abstraction

The application focuses on the information necessary to make a shuttle-priority decision: the location name and its estimated crowd size.

**Information displayed to the user:**

- The name of each bar or location.
- Its estimated crowd count.
- The selected pivot.
- The higher, equal, and lower partitions.
- The final ranked list of locations.

**Information abstracted away:**

- The internal mechanics of Python's recursive function calls.
- Memory allocation and the technical details of how lists are stored.
- Individual index positions and lower-level operations used to manage the lists.

This keeps the interface focused on the sorting logic and its practical purpose, while still allowing users to understand how each partition is created.

### 4. Algorithm Design: Input → Process → Output

**Input:** Users enter or edit a list of bars or locations and their estimated crowd sizes through the Gradio interface. The application represents the prepared data as a Python list of tuples:

`(location_name, crowd_count)`

**Process:** When the user selects "Sort Stops", the application passes the data to the manually implemented Quick Sort algorithm. The algorithm selects a pivot, partitions the locations into higher, equal, and lower groups, and recursively sorts the higher and lower groups. The application records the sorting steps so users can move through the process using the "Next Step" button.

**Output:** The application displays the final locations in descending order of estimated crowd size, along with a step-by-step explanation of how Quick Sort produced the ranking.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[User enters or edits locations and crowd estimates]
    B --> C[Prepare data as a list of tuples]
    C --> D[Call Quick Sort]
    D --> E{Does the current list contain fewer than 2 items?}
    E -->|Yes| F[Return the current list]
    E -->|No| G[Select middle item's crowd count as pivot]
    G --> H[Compare crowd estimates with pivot]
    H --> I[Partition into higher, equal and lower groups]
    I --> J[Recursively sort higher and lower groups]
    J --> K[Combine sorted higher, equal and sorted lower groups]
    F --> L[Return sorted result]
    K --> L
    L --> M[Display final ranking and sorting walkthrough]
    M --> N([End])
```

## Steps to Run (Local)

The application is built using Python and Gradio.

### Requirements

The project dependencies are listed in `requirements.txt`.

Install the required dependencies using:

```bash
pip install -r requirements.txt
```

### Run the Application

After installing the dependencies, run:

```bash
python app.py
```

The application will launch locally and provide a link that can be opened in a web browser.

### Project Files

| File | Description |
|---|---|
| `app.py` | Contains the Quick Sort implementation, helper functions, and Gradio interface. |
| `requirements.txt` | Lists the Python dependencies required to run the application. |
| `README.md` | Provides project documentation, computational thinking, testing evidence, and instructions. |
| `screenshots/` | Contains screenshots demonstrating the application and its sorting process. |

## Render Link

The application is publicly deployed using Render.

**[Queen's NightLink – Live Application](https://queens-nightlink.onrender.com)**

**[GitHub Repository – Queen's NightLink](https://github.com/summerssavannah1-art/Queens-Nightlink-)**

## Testing

The application was tested using different input configurations to check that Quick Sort produces the correct descending order and handles different types of input.

| Test | Input | Expected Result | Actual Result |
|---|---|---|---|
| Typical input | Overtime (4), Grizzly Grill (42), Stauffer (21), West Campus (17), The Toucan (23). | Locations should be ranked from highest to lowest crowd estimate. | **Passed:** Grizzly Grill (42), The Toucan (23), Stauffer (21), West Campus (17), Overtime (4). |
| Different input order | Locations entered in a different order. | The algorithm should produce the same descending ranking regardless of the original order. | **Passed:** Locations were correctly ranked in descending order. |
| Equal crowd estimates | Two or more locations assigned the same crowd estimate. | Locations with equal estimates should be placed together in the equal partition and appear at the same ranking level. | **Passed:** Equal crowd estimates were grouped together correctly. |
| Single location | A list containing one location. | The location should be returned without further partitioning. | **Passed:** The base case returned the single location correctly. |
| Empty input | An empty list of locations. | The algorithm should return an empty result without producing an error. | **Passed:** The empty list was handled by the base case without a sorting error. |

The tests were used to verify the sorting order, the handling of equal values, and the algorithm's base cases. The step-by-step walkthrough was also checked to ensure that the selected pivot and resulting partitions were displayed correctly.

## Author & Acknowledgment

**Author:** Savannah Summers  
**Course:** CISC 121

### Sources and References

- **CISC 121 Project Guidelines (Fall 2026):** Course-provided assignment instructions and marking rubric. The project structure, algorithm requirements, computational thinking criteria, and testing requirements were based on these guidelines.
- **[Gradio Documentation](https://www.gradio.app/docs/):** Referenced for the Gradio components, Blocks interface, and event listeners used to build the application.
- **[GitHub Documentation – Creating Diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams):** Referenced for embedding the Mermaid flowchart in this README.

### AI Acknowledgment

OpenAI ChatGPT was used as a supplementary learning and development resource to assist with understanding algorithm concepts, troubleshooting Python and Gradio code, debugging, and organizing and editing project documentation. The author reviewed, integrated, and tested the application throughout development.
