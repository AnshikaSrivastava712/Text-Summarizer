from huggingface_hub import HfApi

# Initialize Hugging Face API
api = HfApi()

# Upload your trained model
api.upload_folder(
    folder_path="saved_summary_model",
    repo_id="Anshika712/t5-text-summarizer",
    repo_type="model",
    commit_message="Upload fine-tuned T5 summarization model"
)

print("Model uploaded successfully!")