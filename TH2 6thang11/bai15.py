text = input("Nhập đoạn văn: ")
text = text.lower()

for ch in ".,!?":
    text = text.replace(ch, "")
print(text)

words = text.split()

word_count = {}
for w in words:
    word_count[w] = word_count.get(w, 0) + 1

sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)

print("Từ - Số lần xuất hiện:")
for w, count in sorted_words:
    print(w, "-", count)
