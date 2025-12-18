# Deploying GDA to Vercel

## Prerequisites

1. **Vercel Account**: Sign up at [vercel.com](https://vercel.com)
2. **Vercel CLI**: Install globally
   ```bash
   npm install -g vercel
   ```

## Deployment Steps

### 1. Install Vercel CLI (if not already installed)

```bash
npm install -g vercel
```

### 2. Login to Vercel

```bash
vercel login
```

Follow the prompts to authenticate.

### 3. Navigate to GDA Directory

```bash
cd /Users/shobhitmacx/1_day_deadline/GDA
```

### 4. Deploy to Vercel

**First Deployment:**
```bash
vercel
```

You'll be asked:
- Set up and deploy? **Y**
- Which scope? Select your account
- Link to existing project? **N**
- What's your project's name? **gda** (or any name)
- In which directory is your code located? **./** (press Enter)

**Production Deployment:**
```bash
vercel --prod
```

### 5. Set Environment Variables

After first deployment, add your OpenAI API key:

**Via Vercel Dashboard:**
1. Go to [vercel.com/dashboard](https://vercel.com/dashboard)
2. Select your GDA project
3. Go to **Settings** → **Environment Variables**
4. Add:
   - **Name**: `OPENAI_API_KEY`
   - **Value**: `your-actual-openai-api-key`
   - **Environments**: Check all (Production, Preview, Development)
5. Click **Save**

**Via CLI:**
```bash
vercel env add OPENAI_API_KEY
```
Then enter your API key when prompted.

### 6. Redeploy After Setting Environment Variable

```bash
vercel --prod
```

### 7. Access Your Deployed App

Vercel will provide a URL like:
```
https://gda-yourname.vercel.app
```

---

## Project Structure for Vercel

```
GDA/
├── api/
│   └── index.py          # Vercel serverless entry point
├── static/
│   ├── index.html
│   ├── css/
│   └── js/
├── app.py                # Flask app (imported by api/index.py)
├── agent.py              # GDA core logic
├── requirements.txt      # Python dependencies
├── vercel.json           # Vercel configuration
└── .vercelignore         # Files to exclude from deployment
```

---

## Important Notes

### ⚠️ Serverless Limitations

1. **Cold Starts**: First request may be slower (3-5 seconds)
2. **Execution Timeout**: Vercel free tier has 10-second timeout
   - GDA responses take 5-20 seconds
   - Consider upgrading to Pro plan (60-second timeout)
3. **No Persistent Storage**: `uploads/` directory won't persist
   - Files uploaded are temporary per function execution
   - For production, use cloud storage (AWS S3, etc.)

### Environment Variables

Add these in Vercel dashboard:
- `OPENAI_API_KEY` (required)
- `OPENAI_MODEL` (optional, defaults to `gpt-4`)
- `TEMPERATURE` (optional, defaults to `0.2`)

### Custom Domain (Optional)

1. Go to project settings in Vercel dashboard
2. Navigate to **Domains**
3. Add your custom domain (e.g., `gda.odisha.gov.in`)
4. Follow DNS configuration instructions

---

## Testing Deployment

### Health Check
```bash
curl https://your-app.vercel.app/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "Governance Drafting Agent",
  "version": "1.0.0"
}
```

### Generate Draft Test
```bash
curl -X POST https://your-app.vercel.app/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "document_type": "note",
    "language": "en",
    "input_data": "Test deployment",
    "department": "IT Department",
    "subject": "Test"
  }'
```

---

## Troubleshooting

### Issue: Build Failed
**Solution**: Check `requirements.txt` for incompatible packages
```bash
vercel logs
```

### Issue: Function Timeout
**Solution**: 
- Upgrade to Vercel Pro for 60-second timeout
- Or optimize OpenAI API calls

### Issue: Environment Variable Not Working
**Solution**:
- Ensure variable is set in Vercel dashboard
- Redeploy after adding variables: `vercel --prod`

### Issue: Static Files Not Loading
**Solution**: Check `vercel.json` routes configuration

---

## Continuous Deployment

### GitHub Integration (Recommended)

1. Push GDA to GitHub repository
2. In Vercel dashboard, click **Import Project**
3. Select your GitHub repo
4. Vercel will auto-deploy on every `git push`

**Benefits:**
- Automatic deployments on push
- Preview deployments for branches
- Easy rollbacks

---

## Alternative: Manual Deployment

If you don't want continuous deployment:

```bash
# Deploy to preview
vercel

# Deploy to production
vercel --prod
```

---

## Monitoring

**View Logs:**
```bash
vercel logs https://your-app.vercel.app
```

**Via Dashboard:**
1. Go to Vercel project
2. Click **Deployments**
3. Select a deployment
4. View **Runtime Logs**

---

## Scaling Considerations

**Free Tier Limits:**
- 100 GB bandwidth/month
- 100 hours serverless function execution/month
- 10-second timeout

**Pro Tier (if needed):**
- Unlimited bandwidth
- Unlimited function execution
- 60-second timeout
- Custom domains with SSL

---

## Security Best Practices

1. **Never commit `.env` file**
2. **Use Vercel environment variables** for API keys
3. **Enable CORS restrictions** in production
4. **Monitor usage** in Vercel dashboard

---

## Local Testing Before Deployment

```bash
# Test locally
vercel dev

# Access at http://localhost:3000
```

---

## Update Deployment

Whenever you make changes:

```bash
vercel --prod
```

Or use GitHub integration for automatic deployments.

---

**Your GDA is now live on Vercel! 🚀**

For questions or issues, check Vercel documentation: https://vercel.com/docs
