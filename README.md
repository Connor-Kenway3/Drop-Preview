# Drop Preview

An allocation checker built after discovering the API endpoints used by **Clique-powered claim checkers**.

Some projects upload allocation data on the backend hours before the public claim page goes live. If the endpoint is live, this app can already read it.

### What this does
- Uses discovered Clique checker API endpoints  
- Lets you check allocations as soon as data is uploaded  
- Works only when backend data exists  

Live: https://drop-preview.vercel.app

---

### ⚠️ Update (Deprecated)
This early-checker no longer works.

Previously, Clique app IDs followed a predictable format. That has changed - an additional hashed segment is now required, which can’t be discovered unless the official claim site is live.
