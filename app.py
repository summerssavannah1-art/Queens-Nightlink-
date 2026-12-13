

import gradio as gr
import os

#1. quicksort


#sorting function
def quicksort(a, steps):
  if len(a) < 2:
    steps.append({"type": "base_case",
                  "items": a.copy()
                  })
    
    return a
  
  pivot = a[len(a)//2][1]
  lower, equal, higher = [], [], []
  
  for stop in a:
    if stop[1] < pivot:
      lower.append(stop)
    elif stop[1] > pivot:
      higher.append(stop)
    else: # stop == piv:
      equal.append(stop)
  
#record pivot and partitions

  steps.append({
      "type": "partition",
      "items": a.copy(),
      "pivot": pivot,
      "higher": higher.copy(),
      "equal": equal.copy(),
      "lower": lower.copy()
  })

#recusrively sort both partitions
  sorted_higher = quicksort(higher, steps)
  sorted_lower = quicksort(lower, steps)

#combine the sorted partitions
  result = sorted_higher + equal + sorted_lower

#record the completed result
  steps.append({
      "type": "complete",
      "items": result.copy()
  }) 

  return result


shuttle_stops = [
    ("Overtime", 4),
    ("Grizzly Grill ", 42),
    ("Stauffer", 21),
    ("West Campus", 17),
    ("The Toucan", 23)]

steps = [] 
sorted_stops = quicksort(shuttle_stops, steps)
print("Priority:", sorted_stops)


for i, step in enumerate(steps):
    print(f"\nStep {i + 1}: {step['type']}")

    if step["type"] == "partition":
        print("Current list:", step["items"])
        print("Pivot:", step["pivot"])
        print("Higher:", step["higher"])
        print("Equal:", step["equal"])
        print("Lower:", step["lower"])

    elif step["type"] == "base_case":
        print("Items:", step["items"])

    elif step["type"] == "complete":
        print("Sorted result:", step["items"])


#test basecase/ edgecases
empty_stops = [] 
one_stop= [("Grizzly Grill", 42)]
already_sorted = [("A", 50), ("B", 30), ("C", 10)]
reverse_sorted = [("A", 10), ("B", 30), ("C", 50)]

test_same = [("Stauffer", 21),
    ("West Campus", 8),
    ("Stauffer", 21)]
print(quicksort(test_same, steps))


#extract table from gradio, extract stop name and crowd estimate

def prepare_stops(data):
    stops = []

    for row in data:
        name = row[0]
        crowd = row[1]

        if name and crowd is not None:
            stops.append((name, int(crowd)))

    return stops



    #2 helper functions

#processing and display functions

def run_sort(data):
    stops = prepare_stops(data)

    steps = []
    sorted_stops = quicksort(stops, steps)

    return steps, sorted_stops


def format_stops(stops):
    if not stops:
        return "None"

    return "\n".join(
        f"{name} — {crowd} people"
        for name, crowd in stops
    )

def display_step(steps, current_step):

    if current_step >= len(steps):
        return "Sorting process complete.", current_step

    step = steps[current_step]

    if step["type"] == "partition":
        output = f"""
STEP {current_step + 1}: PARTITION

Current list:
{format_stops(step["items"])}

Selected pivot: {step["pivot"]}

Higher:
{format_stops(step["higher"])}

Equal:
{format_stops(step["equal"])}

Lower:
{format_stops(step["lower"])}
"""

    elif step["type"] == "base_case":
        output = f"""
STEP {current_step + 1}: BASE CASE

Items:
{format_stops(step["items"])}

This partition contains fewer than two items,
so no further sorting is needed.
"""

    elif step["type"] == "complete":
        output = f"""
STEP {current_step + 1}: COMPLETED PARTITION

Sorted result:
{format_stops(step["items"])}
"""

    return output, current_step + 1


def reset_step():
    return 0, ""



    #3 #overall app

def add_location(data, name, crowd):
    if not name or crowd is None:
        return data

    data = list(data)
    data.append([name, int(crowd)])

    return data



with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="teal",
        secondary_hue="orange",
        neutral_hue="slate"
    ),
    css="""
    @import url('https://fonts.googleapis.com/css2?family=Volkhov:wght@400;700&family=Open+Sans:wght@400;600;700&display=swap');

    /* Main background and font */
    .gradio-container {
        background-color: #193653 !important;
        color: #F7F0E3 !important;
        font-family: 'Open Sans', Arial, sans-serif !important;
    }

    /* Main title */
    .main-title {
        background-color: #10263D;
        color: #F7F0E3;
        text-align: center;
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 20px;
    }

    .main-title h1 {
        font-family: 'Volkhov', Georgia, serif !important;
        font-size: 42px !important;
        font-weight: 700 !important;
        color: #F7F0E3 !important;
    }

    .main-title h3 {
        color: #5ED6C1 !important;
    }

    /* Section headings */
    .gradio-container h2,
    .gradio-container h3 {
        color: #F7F0E3 !important;
    }

    /* Component labels */
    .gradio-container label {
        color: #F7F0E3 !important;
    }

    /* Light blue input boxes */
    .gradio-container input,
    .gradio-container textarea {
        background-color: #DCEAF4 !important;
        color: #193653 !important;
        border-color: #B8CEDF !important;
    }

    /* Input placeholders */
    .gradio-container input::placeholder,
    .gradio-container textarea::placeholder {
        color: #64748B !important;
    }

    /* Data table */
    .gradio-container table {
        background-color: #DCEAF4 !important;
        color: #193653 !important;
    }

    .gradio-container td,
    .gradio-container th {
        background-color: #DCEAF4 !important;
        color: #193653 !important;
    }

    /* Buttons */
    button.primary {
        background-color: #168C83 !important;
        color: white !important;
        border-radius: 10px !important;
    }

    /* Tagline under the main title */
    .main-title p {
    color: white !important;
}

    /* Description under Choose Your Stops */
    .section-title p {
    color: white !important;
} 

    """
) as demo:

    # Store sorting information
    steps_state = gr.State([])
    current_step = gr.State(0)

    # Main heading
    gr.Markdown(
        """
        # 🍺 Queen's NightLink

        ### Kingston's Late-Night Shuttle

        Good nights out. Safer rides home.
        """,
        elem_classes=["main-title"]
    )

    # 1. Editable shuttle stop table
    gr.Markdown(
        """
        ## 1. Choose Your Stops

        Add or edit the locations the shuttle should prioritize.
        """,
        elem_classes=["section-title"]
    )

   
    stop_input = gr.Dataframe(
        headers=["Bar / Location", "Estimated Crowd"],
        value=[
            ["Overtime", 4],
            ["Grizzly Grill", 42],
            ["Stauffer", 21],
            ["West Campus", 17],
            ["The Toucan", 23]
        ],
        datatype=["str", "number"],
        row_count=5,
        col_count=(2, "fixed"),
        type="array",
        interactive=True
    )

    # Add a location
    with gr.Row():
        new_location = gr.Textbox(
            label="New Bar / Location",
            placeholder="Enter location name"
        )

        new_crowd = gr.Number(
            label="Estimated Crowd",
            precision=0,
            minimum=0
        )

    add_button = gr.Button("Add Location")

    add_button.click(
        fn=add_location,
        inputs=[stop_input, new_location, new_crowd],
        outputs=stop_input
    )

    # Sorting button
    sort_button = gr.Button("Sort Stops")

    # 2. Sorting walkthrough
    gr.Markdown("## 2. Watch the Priorities Take Shape")

    step_output = gr.Textbox(
        label="Sorting Steps",
        interactive=False,
        lines=12
    )

    next_button = gr.Button("Next Step")

    next_button.click(
        fn=display_step,
        inputs=[steps_state, current_step],
        outputs=[step_output, current_step]
    )

    # 3. Final ranking
    gr.Markdown("## 3. Recommended Stop Priority")

    ranking_output = gr.Textbox(
        label="Ranked Shuttle Stops",
        interactive=False,
        lines=6
    )

    # Connect sorting function and reset walkthrough
    sort_button.click(
        fn=run_sort,
        inputs=stop_input,
        outputs=[steps_state, ranking_output]
    ).then(
        fn=reset_step,
        inputs=None,
        outputs=[current_step, step_output]
    )


demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 10000))
)
