import hashlib
st="abhaydodiya"
result=hashlib.sha512(st.encode())
print(result.hexdigest())
print("\r")
result=hashlib.sha1(st.encode())
print(result.hexdigest())