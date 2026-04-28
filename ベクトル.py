import numpy as np

# 1. ベクトルの定義
# a = (a1, a2), b = (b1, b2)
a = np.array([3, 4])
b = np.array([5, 12])

# --- 簡単版 (成分計算) ---
# a1*b1 + a2*b2
dot_product_simple = a[0]*b[0] + a[1]*b[1]

# --- 複雑版 (幾何学的定義) ---
# ||a|| * ||b|| * cos(theta)
norm_a = np.linalg.norm(a)  # ベクトルaの長さ
norm_b = np.linalg.norm(b)  # ベクトルbの長さ

# 二つのベクトルがなす角 theta を求める 
# 実際には np.dot() を使うのが一般的です
cos_theta = np.dot(a, b) / (norm_a * norm_b)
dot_product_complex = norm_a * norm_b * cos_theta

# --- NumPyの標準的な方法 ---
dot_product_numpy = np.dot(a, b)

print(f"簡単版の結果: {dot_product_simple}")
print(f"複雑版の結果: {dot_product_complex}")
print(f"NumPy関数での結果: {dot_product_numpy}")