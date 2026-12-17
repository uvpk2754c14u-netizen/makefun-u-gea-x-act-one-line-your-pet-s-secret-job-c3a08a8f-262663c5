import os

ANSWER = '當客廳陷入死寂，耳邊傳來規律的滑鼠點擊聲，那是你家布偶貓正在暗中操控全球貓糧期貨。'

def validate_single_line(text: str) -> str:
    if not isinstance(text, str) or not text.strip():
        raise ValueError('Answer must be non-empty text.')
    if '\n' in text or '\r' in text:
        raise ValueError('Answer must be a single line.')
    if not (1 <= len(text) <= 199):
        raise ValueError('Answer length must be between 1 and 199 characters.')
    return text

def write_entry(path: str = '/output/entry.txt') -> str:
    validated = validate_single_line(ANSWER)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(validated)
    return path

if __name__ == '__main__':
    write_entry()
