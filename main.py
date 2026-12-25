import os

LINE = "My 2026 gets 3 stars: excellent character development, awful pacing, and I paid for every plot twist in coffee."


def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')


if __name__ == '__main__':
    main()
