import requests
import time
import sys

# Update this URL after deployment
RUNPOD_URL = "YOUR_RUNPOD_URL_HERE"  # e.g., "https://xxxxx-11434.proxy.runpod.net"

def test_generate():
    """Test the /api/generate endpoint"""
    print("=" * 60)
    print("Testing /api/generate endpoint...")
    print("=" * 60)

    start_time = time.time()

    try:
        response = requests.post(
            f"{RUNPOD_URL}/api/generate",
            json={
                "model": "qwen-career",
                "prompt": "What are the top 3 skills for a software engineer?",
                "max_tokens": 50,
                "temperature": 0.7,
                "top_p": 0.9
            },
            timeout=60
        )

        elapsed_time = time.time() - start_time

        print(f"✅ Status Code: {response.status_code}")
        print(f"⏱️  Time taken: {elapsed_time:.2f} seconds")
        print(f"📝 Response:\n{response.json()}")
        print()

        return elapsed_time

    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def test_chat():
    """Test the /api/chat endpoint"""
    print("=" * 60)
    print("Testing /api/chat endpoint...")
    print("=" * 60)

    start_time = time.time()

    try:
        response = requests.post(
            f"{RUNPOD_URL}/api/chat",
            json={
                "model": "qwen-career",
                "messages": [
                    {
                        "role": "user",
                        "content": "Hey how are you"
                    }
                ],
                "max_tokens": 50,
                "temperature": 0.7,
                "top_p": 0.9
            },
            timeout=60
        )

        elapsed_time = time.time() - start_time

        print(f"✅ Status Code: {response.status_code}")
        print(f"⏱️  Time taken: {elapsed_time:.2f} seconds")
        print(f"📝 Response:\n{response.json()}")
        print()

        return elapsed_time

    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def test_health():
    """Test health endpoints"""
    print("=" * 60)
    print("Testing health endpoints...")
    print("=" * 60)

    try:
        # Test root
        response = requests.get(f"{RUNPOD_URL}/")
        print(f"Root endpoint: {response.json()}")

        # Test version
        response = requests.get(f"{RUNPOD_URL}/api/version")
        print(f"Version endpoint: {response.json()}")
        print()

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    if RUNPOD_URL == "YOUR_RUNPOD_URL_HERE":
        print("❌ Please update RUNPOD_URL in the script first!")
        sys.exit(1)

    print("\n🚀 Starting RunPod GPU Performance Tests\n")

    # Test health
    test_health()

    # Test generate endpoint
    generate_time = test_generate()

    # Test chat endpoint
    chat_time = test_chat()

    # Summary
    print("=" * 60)
    print("📊 PERFORMANCE SUMMARY")
    print("=" * 60)
    if generate_time:
        print(f"Generate (50 tokens): {generate_time:.2f} seconds")
    if chat_time:
        print(f"Chat (50 tokens): {chat_time:.2f} seconds")
    print("\n💡 Compare this with Railway's ~50 seconds!")
    print("   If < 10 seconds → GPU is the solution ✨")
    print("   If still ~50 seconds → Setup needs fixing 🔧")
