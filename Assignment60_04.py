x = 2
w = 0.5
b = 0.1
target = 1
lr = 0.01  

y_pred = (x * w) + b
print("Target : ",target)
print("Prediction : ",y_pred)

error = target - y_pred

grad_w = -2 * x * error

new_w = w - lr * grad_w

print("Old Weight:", w)
print("Updated Weight:", new_w)