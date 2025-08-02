import gradio as gr

edited_result = {"text": None, "rating": None}

def launch_review_ui(text):
    def submit_review(edited_text, rating):
        edited_result["text"] = edited_text
        edited_result["rating"] = int(rating)
        demo.close()
        return "Submitted successfully!", ""

    with gr.Blocks() as demo:
        gr.Markdown("🔍 **AI Output Preview**")
        text_area = gr.Textbox(value=text, lines=20, label="Edit the AI output")
        rating = gr.Slider(minimum=1, maximum=10, step=1, label="Rate the result (1–10)")
        submit_btn = gr.Button("Submit Review")
        status = gr.Textbox(label="Status")
        empty = gr.Textbox(visible=False)

        submit_btn.click(fn=submit_review, inputs=[text_area, rating], outputs=[status, empty])

    demo.launch()

def human_review(text):
    launch_review_ui(text)
    return edited_result["text"] or text, edited_result["rating"] or 1