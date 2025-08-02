from scraper.fetch_chapter import fetch_and_screenshot
from ai.ai_writer import ai_writer
from ai.ai_reviewer import ai_reviewer
from ui.review_ui import human_review
from voice.voice_input import transcribe_voice_input

def calculate_reward(text, score):
    return min(len(text.split()) / 500, 1.0) * (score / 10)

def run_pipeline():
    print("🎙️ Speak the chapter name or press Enter to use default:")
    spoken = transcribe_voice_input()
    spoken = spoken or input("⌨️ Type book/chapter (or full URL): ")

    url = spoken if "http" in spoken else f"https://en.wikisource.org/wiki/{spoken.strip().replace(' ', '_')}"
    
    raw_text = fetch_and_screenshot(url)
    ai_written = ai_writer(raw_text)
    ai_reviewed = ai_reviewer(ai_written)
    final_text, score = human_review(ai_reviewed)
    reward = calculate_reward(final_text, score)

    print("✅ Final reward:", reward)

if __name__ == "__main__":
    run_pipeline()