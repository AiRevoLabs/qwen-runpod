# 🚀 Quick Start - 5 Minutes to Test

## Step 1: Build Docker Image (2 min)

```bash
cd runpod-deployment
docker build -t qwen-career-gpu .
```

## Step 2: Push to Docker Hub (2 min)

```bash
# Login to Docker Hub
docker login

# Tag and push
docker tag qwen-career-gpu YOUR_USERNAME/qwen-career-gpu:latest
docker push YOUR_USERNAME/qwen-career-gpu:latest
```

## Step 3: Deploy on RunPod (1 min)

1. Go to https://www.runpod.io/
2. Click **"Deploy"** → **"GPU Pods"**
3. Select **RTX 4090** (24GB VRAM)
4. Settings:
   - **Container Image:** `YOUR_USERNAME/qwen-career-gpu:latest`
   - **Expose HTTP Ports:** `11434`
   - **Container Disk:** `20GB`
5. Click **"Deploy"**

## Step 4: Get Your URL

After deployment, copy the HTTP endpoint:
```
Example: https://xxxxx-11434.proxy.runpod.net
```

## Step 5: Test Performance (30 sec)

```bash
# Update test_client.py with your URL
# RUNPOD_URL = "https://xxxxx-11434.proxy.runpod.net"

python test_client.py
```

## 🎯 What to Expect

### ✅ Success (GPU works):
```
⏱️ Time taken: 3.45 seconds
→ 10-15x faster than Railway!
→ Use GPU hosting
```

### ❌ Still Slow (Setup issue):
```
⏱️ Time taken: 48.23 seconds
→ Debug the setup
→ Can use Railway once fixed
```

## 💡 Pro Tips

1. **First request is slow** (model loading ~30-60s)
2. **Subsequent requests are fast** (2-5s)
3. **Stop when not in use** to save money
4. **Monitor GPU usage** in RunPod dashboard

## 📞 Quick Test via cURL

```bash
# Health check
curl https://xxxxx-11434.proxy.runpod.net/

# Quick test
curl -X POST https://xxxxx-11434.proxy.runpod.net/api/chat \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen-career","messages":[{"role":"user","content":"Hello"}],"max_tokens":50}'
```

## 📚 More Info

- **Full guide:** `README.md`
- **API docs:** `API_ENDPOINTS.md`
- **Comparison:** `COMPARISON.md`
- **Summary:** `DEPLOYMENT_SUMMARY.md`

---

**That's it! Your GPU-accelerated LLM is ready to test! 🎉**
