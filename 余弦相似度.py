import numpy as np


#  计算点积
def get_dot(vec_a, vec_b):
    if len(vec_a) != len(vec_b):
        raise ValueError("两个向量不在同一维度")

    dot_sum = 0
    for a, b in zip(vec_a, vec_b):
        dot_sum += a * b
    return dot_sum


#  计算模长
def get_norm(vec):
    norm_sum = 0
    for v in vec:
        norm_sum += v * v

    return np.sqrt(norm_sum)


#  计算余弦相似度
def cosine_similarity(vec_a, vec_b):
    result = get_dot(vec_a, vec_b) / get_norm(vec_a) * get_norm(vec_b)
    return result


if __name__ == '__main__':
    vec_a = [0.5, 0.5]
    vec_b = [0.5, 0.5]
    vec_c = [0.5, 0.7]
    vec_d = [-0.5, -0.6]

print("ab:", cosine_similarity(vec_a, vec_b))
print("ac:", cosine_similarity(vec_a, vec_c))
print("ad:", cosine_similarity(vec_a, vec_d))
