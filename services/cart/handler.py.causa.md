# Causa remediation draft

Incident: real-pr-test-20260728075056
Service: cart

## Root cause
real PR integration test from Causa

- service: `cart`
- confidence: 0.900
- score: 0.900

## Fix target `services/cart/handler.py`
normalize cart user id before uppercase

```diff
--- a/services/cart/handler.py
+++ b/services/cart/handler.py
@@ suggested fix for cart: normalize cart user id before uppercase @@
# Evidence: real PR integration test from Causa
# Current source excerpt (/tmp/causa-remediation-sandbox/services/cart/handler.py):
 def get_cart(user_id):
     if user_id is None:
         return {"user": None, "items": []}
     return {"user": user_id.upper(), "items": []}
 
 
 def health():
     return "ok"
```

Draft PR only — never auto-merged. CD: GitHub Actions → Argo canary.

```

```
