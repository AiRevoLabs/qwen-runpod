# RunPod GPU Deployment - Performance Test

## 🎯 Purpose

Test whether the 50-second response time is due to:
- **CPU limitation** (Railway) → Solution: Use RunPod GPU
- **Setup issue** → Solution: Fix setup and continue with Railway

## 📊 Current Performance

**Railway (CPU):**
- Response time: ~50 seconds for 50 tokens
- Hardware: 16GB RAM, 8 vCPU (CPU only)
- Cost: ~$50-80/month

**RunPod (GPU) - Target:**
- Response time: <10 seconds for 50 tokens (expected)
- Hardware: GPU (RTX 4090, A40, etc.)
- Cost: ~$0.30-0.80/hour (~$220-580/month for 24/7)

## 🚀 Deployment Steps

### 1. Build the Docker Image Locally (Optional Test)

```bash
cd runpod-deployment

# Build the image
docker build -t qwen-career-gpu .

# Test locally if you have NVIDIA GPU
docker run --gpus all -p 11434:11434 qwen-career-gpu
```

### 2. Deploy to RunPod

#### Option A: Using RunPod Web Interface (Recommended)

1. **Create RunPod Account**
   - Go to https://www.runpod.io/
   - Sign up and add credits ($10 minimum)

2. **Deploy from Docker Hub or Build**

   **If using Docker Hub:**
   - Push your image:
     ```bash
     docker tag qwen-career-gpu yourusername/qwen-career-gpu:latest
     docker push yourusername/qwen-career-gpu:latest
     ```

   **Or build on RunPod:**
   - Use the GitHub integration to build from your repo

3. **Create Pod**
   - Click "Deploy" → "GPU Pods"
   - Select GPU: **RTX 4090** (24GB VRAM) or **A40** (48GB VRAM)
   - Container Configuration:
     - **Image**: `yourusername/qwen-career-gpu:latest`
     - **Expose HTTP Ports**: `11434`
     - **Container Disk**: 20GB
     - **Volume Disk**: Not needed
   - Click "Deploy"

4. **Get Pod URL**
   - Once running, note the HTTP endpoint
   - Example: `https://xxxxx-11434.proxy.runpod.net`

#### Option B: Using RunPod CLI

```bash
# Install RunPod CLI
pip install runpod

# Login
runpod login

# Deploy pod
runpod deploy \
  --name qwen-career-gpu \
  --image yourusername/qwen-career-gpu:latest \
  --gpu "RTX 4090" \
  --ports 11434 \
  --disk 20
```

### 3. Test Performance

Update the URL in `test_client.py`:

```python
RUNPOD_URL = "https://xxxxx-11434.proxy.runpod.net"
```

Run the test:

```bash
python test_client.py
```

Expected output:
```
🚀 Starting RunPod GPU Performance Tests

Testing health endpoints...
Root endpoint: {'message': 'llama.cpp server is running', 'status': 'ready', 'gpu': 'enabled'}
Version endpoint: {'version': 'llama.cpp-python', 'status': 'ready', 'gpu': 'enabled'}

Testing /api/generate endpoint...
✅ Status Code: 200
⏱️  Time taken: 3.45 seconds
📝 Response: {...}

Testing /api/chat endpoint...
✅ Status Code: 200
⏱️  Time taken: 3.78 seconds
📝 Response: {...}

📊 PERFORMANCE SUMMARY
Generate (50 tokens): 3.45 seconds
Chat (50 tokens): 3.78 seconds

💡 Compare this with Railway's ~50 seconds!
   If < 10 seconds → GPU is the solution ✨
   If still ~50 seconds → Setup needs fixing 🔧
```

## 🔍 Key Differences from Railway Setup

### Server Configuration (server.py)

**Railway (CPU):**
```python
llm = Llama(
    model_path="/app/model/qwen-career.gguf",
    n_ctx=2048,
    n_threads=4,  # CPU threads
    verbose=False
)
```

**RunPod (GPU):**
```python
llm = Llama(
    model_path="/app/model/qwen-career.gguf",
    n_ctx=2048,
    n_gpu_layers=-1,  # ⭐ Offload ALL layers to GPU
    n_threads=4,
    verbose=False
)
```

### Dockerfile

**Railway:**
- Base: `ubuntu:22.04`
- No CUDA support
- Standard llama-cpp-python

**RunPod:**
- Base: `nvidia/cuda:12.1.0-devel-ubuntu22.04` ⭐
- CUDA 12.1 support
- GPU-compiled llama-cpp-python: `CMAKE_ARGS="-DLLAMA_CUBLAS=on"` ⭐

## 📈 Decision Matrix

### If RunPod Response Time < 10 seconds:
✅ **CPU was the bottleneck**
- Use RunPod or similar GPU provider
- Benefits: 5-10x faster responses
- Tradeoff: 3-7x higher cost

**GPU Provider Options:**
1. **RunPod** (~$0.30-0.80/hr)
2. **Vast.ai** (~$0.20-0.50/hr)
3. **Lambda Labs** (~$0.50-1.10/hr)
4. **Modal** (serverless, pay per request)

### If RunPod Response Time Still ~50 seconds:
❌ **Setup issue - not hardware**
- Fix the setup issues
- Can continue using Railway (cheaper)
- Potential issues to investigate:
  - Model loading inefficiency
  - Tokenization overhead
  - Prompt formatting issues
  - Memory bottlenecks
  - Network latency

## 💰 Cost Comparison

### Railway (Current - CPU)
- **24/7 hosting**: ~$50-80/month
- **Resources**: 16GB RAM, 8 vCPU
- **Speed**: ~50 seconds/request

### RunPod (GPU - RTX 4090)
- **24/7 hosting**: ~$220/month ($0.30/hr)
- **On-demand**: $0.30/hr (stop when not in use)
- **Resources**: 24GB VRAM, GPU acceleration
- **Expected speed**: 2-5 seconds/request

### Hybrid Approach
- **Railway**: Keep for non-critical workloads
- **RunPod**: Use on-demand for peak times
- **Total**: ~$50-120/month (Railway + occasional RunPod)

## 🛠️ Troubleshooting

### Model Won't Load
```bash
# Check logs
docker logs <container_id>

# Check GPU availability
nvidia-smi
```

### CUDA Errors
- Ensure GPU has at least 8GB VRAM (16GB recommended)
- Check CUDA compatibility: Model needs CUDA 11.7+

### Slow Loading (but fast inference)
- Normal: First request loads model (~30-60s)
- Subsequent requests: Fast (<5s)

### Port Not Accessible
- Check RunPod port exposure settings
- Ensure port 11434 is mapped correctly

## 📝 Next Steps After Testing

1. **If GPU works well:**
   - Set up auto-shutdown for cost savings
   - Implement request queueing
   - Consider serverless options (Modal, Replicate)

2. **If CPU is sufficient:**
   - Optimize Railway setup
   - Investigate caching strategies
   - Profile the application

## 🔗 Useful Links

- [RunPod Documentation](https://docs.runpod.io/)
- [llama-cpp-python GPU Guide](https://github.com/abetlen/llama-cpp-python#installation-with-hardware-acceleration)
- [Model on Hugging Face](https://huggingface.co/Amritansh8/qwen-career-optimized-cloned)

---

**Created for performance testing - Railway CPU vs RunPod GPU comparison**
