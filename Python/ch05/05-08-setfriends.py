# %% 06-08setfriends.py
# 1. 두 명의 친구 목록을 합친 후 중복된 친구를 제거합니다.
friend_list1 = {"Alice", "Bob", "Charlie", "David"}
friend_list2 = {"Charlie", "Eve", "Frank", "Alice"}
combined_friends = friend_list1.union(friend_list2)
print("모든 친구:", combined_friends)

# 2. 두 명의 친구 목록에서 공통된 친구를 찾습니다.
common_friends = friend_list1.intersection(friend_list2)
print("공통된 친구:", common_friends)

# 3. 첫 번째 친구 목록에서 두 번째 친구 목록에 없는 친구를 찾습니다.
unique_to_list1 = friend_list1.difference(friend_list2)
print("첫 번째 목록에만 있는 친구:", unique_to_list1)

# 4. 두 명의 친구 목록에서 중복된 친구를 제거합니다.
unique_friends = friend_list1.symmetric_difference(friend_list2)
print("중복 제거된 친구 목록:", unique_friends)

# 5. 선호하는 색깔을 입력하고, 두 명의 친구 중에서 공통된 취향을 가진 친구를 찾습니다.
my_colors = {"Blue", "Green", "Red"}
friend1_colors = {"Blue", "Green", "Yellow"}
friend2_colors = {"Red", "Green", "Blue"}

common_color_friends1 = friend1_colors.intersection(my_colors)
common_color_friends2 = friend2_colors.intersection(my_colors)

print("첫 번째 친구의 공통된 취향:", common_color_friends1)
print("두 번째 친구의 공통된 취향:", common_color_friends2)
