"""Build the document index when a Gemini key is configured for deployment."""

import os


if __name__ == "__main__":
    if os.getenv("GEMINI_API_KEY"):
        from ingest import main

        main()
    else:
        print("GEMINI_API_KEY is not set; deploying the interface without live answers.")
