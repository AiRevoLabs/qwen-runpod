# API Endpoints Reference

## Base URL
```
RunPod: https://xxxxx-11434.proxy.runpod.net
Railway: https://llm-production-d199.up.railway.app
```

## Health Check Endpoints

### GET `/`
**Description:** Root endpoint, server status

**Request:**
```bash
curl https://your-url/
```

**Response:**
```json
{
  "message": "llama.cpp server is running",
  "status": "ready",
  "gpu": "enabled"  // Only on RunPod
}
```

### GET `/api/version`
**Description:** API version and status

**Request:**
```bash
curl https://your-url/api/version
```

**Response:**
```json
{
  "version": "llama.cpp-python",
  "status": "ready",
  "gpu": "enabled"  // Only on RunPod
}
```

## Generation Endpoints

### POST `/api/generate`
**Description:** Simple text generation

**Request:**
```bash
curl -X POST https://your-url/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen-career",
    "prompt": "What are the top 3 skills for a software engineer?",
    "max_tokens": 50,
    "temperature": 0.7,
    "top_p": 0.9,
    "stop": []
  }'
```

**Response:**
```json
{
  "model": "qwen-career",
  "response": "1. Programming Languages...",
  "done": true
}
```

**Parameters:**
- `model` (string): Model name - "qwen-career"
- `prompt` (string): The prompt text
- `max_tokens` (int, default=512): Maximum tokens to generate
- `temperature` (float, default=0.7): Randomness (0.0-1.0)
- `top_p` (float, default=0.9): Nucleus sampling (0.0-1.0)
- `stop` (array, default=[]): Stop sequences

### POST `/api/chat`
**Description:** Chat-based generation with message history

**Request:**
```bash
curl -X POST https://your-url/api/chat \
  -H "Content-Type: application/json" \
  -d '{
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
  }'
```

**Response:**
```json
{
  "model": "qwen-career",
  "message": {
    "role": "assistant",
    "content": "Hello! I'm doing well, thank you for asking..."
  },
  "done": true
}
```

**Parameters:**
- `model` (string): Model name - "qwen-career"
- `messages` (array): Array of message objects
  - `role` (string): "user", "assistant", or "system"
  - `content` (string): Message text
- `max_tokens` (int, default=512): Maximum tokens to generate
- `temperature` (float, default=0.7): Randomness (0.0-1.0)
- `top_p` (float, default=0.9): Nucleus sampling (0.0-1.0)

## Example: Multi-turn Conversation

```bash
curl -X POST https://your-url/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen-career",
    "messages": [
      {
        "role": "user",
        "content": "I am a software engineer with 3 years of experience."
      },
      {
        "role": "assistant",
        "content": "Great! How can I help you with your career?"
      },
      {
        "role": "user",
        "content": "What skills should I learn to become a senior developer?"
      }
    ],
    "max_tokens": 200,
    "temperature": 0.7
  }'
```

## Performance Testing

### Test Script (Python)
```python
import requests
import time

url = "https://your-url/api/chat"

start = time.time()
response = requests.post(url, json={
    "model": "qwen-career",
    "messages": [{"role": "user", "content": "Hello"}],
    "max_tokens": 50
})
elapsed = time.time() - start

print(f"Time: {elapsed:.2f}s")
print(f"Response: {response.json()}")
```

### Test Script (cURL)
```bash
time curl -X POST https://your-url/api/chat \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen-career","messages":[{"role":"user","content":"Hello"}],"max_tokens":50}'
```

## Error Responses

### 500 Internal Server Error
```json
{
  "detail": "Failed to load model: ..."
}
```

### 400 Bad Request
```json
{
  "detail": "Invalid request format"
}
```

## System Prompt

The model uses this system prompt automatically:

```
You are a career counselor and recruitment expert.
Provide helpful career advice, resume tips, and job search guidance.
```

## Performance Benchmarks

### Expected Response Times

| Tokens | Railway (CPU) | RunPod (GPU) |
|--------|---------------|--------------|
| 50     | ~50s          | 2-5s         |
| 100    | ~100s         | 4-8s         |
| 500    | ~500s         | 15-30s       |

### Cold Start vs Warm Start

- **Cold Start**: First request after deployment (model loading)
  - Railway: ~60-90s
  - RunPod: ~30-60s

- **Warm Start**: Subsequent requests (model in memory)
  - Railway: ~50s per request
  - RunPod: 2-5s per request

## Rate Limiting

No rate limiting currently implemented. Consider adding:
- Max concurrent requests: 1-2 (CPU), 3-5 (GPU)
- Request timeout: 60s (CPU), 30s (GPU)
- Queue system for multiple requests

## Notes

1. **First request** takes longer (model loading)
2. **Subsequent requests** are faster (model cached in memory)
3. **GPU version** has `n_gpu_layers=-1` for maximum acceleration
4. **Stop sequences** are automatically added: `["User:", "System:", "#"]`
5. **Repeat penalty** is set to 1.1 to reduce repetition

## Comparing Performance

```bash
# Test both endpoints side-by-side
echo "Testing Railway..."
time curl -s -X POST https://railway-url/api/chat \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen-career","messages":[{"role":"user","content":"Hello"}],"max_tokens":50}' \
  > railway_response.json

echo "Testing RunPod..."
time curl -s -X POST https://runpod-url/api/chat \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen-career","messages":[{"role":"user","content":"Hello"}],"max_tokens":50}' \
  > runpod_response.json

# Compare results
diff railway_response.json runpod_response.json
```
