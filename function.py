def check_func(port):
	if port>1024:
		return "Suspicious"
	else:
		return "All Good"

ports=[12,34,56,7890,123,5467]
for p in ports:
	result=check_func(p)
	print(p," is ",result)
