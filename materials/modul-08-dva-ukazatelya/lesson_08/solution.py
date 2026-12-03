"""Занятие 8. Два указателя.

Заполните тела функций. Проверка: python -m pytest tests.py -v
Замер: python bench.py
"""


def pair_sum_brute(prices, target):
    """Перебор всех пар. Задача 1, первая версия.

    prices — цены по возрастанию, target — сумма сертификата.
    Возвращает пару индексов (i, j), i < j, с prices[i] + prices[j] == target,
    или None, если такой пары нет. Список не меняется.
    Время O(n²), память O(1).
    """
    n = len(prices)
    for i in range(n):
        for j in range(i + 1, n):
            if prices[i] + prices[j] == target:

                return (i, j)
    return None


def pair_sum(prices, target):
    """Указатели навстречу. Задача 1, вторая версия.

    Тот же контракт, что у pair_sum_brute.
    Время O(n), память O(1).
    """
    left, right = 0, len(prices) - 1
    while left < right:
        s = prices[left] + prices[right]
        if s == target:
            return (left, right)
        if s < target:
            left += 1
        else:
            right -= 1
    return None


def dedup_sorted(ids):
    """Удаление повторов из отсортированного списка на месте. Задача 2.

    После вызова в ids остаются различные значения по возрастанию.
    Возвращает их число. Новый список не создаётся, один del ids[k:] после цикла разрешён.
    Время O(n), память O(1).
    """
    if not ids:
        return 0
    k = 1                              # первая позиция «куда писать»
    for i in range(1, len(ids)):
        if ids[i] != ids[k - 1]:       # новое значение, а не повтор
            ids[k] = ids[i]
            k += 1
    del ids[k:]
    return k
def compress(chars):
    if not chars:
        return 0
    n = len(chars)
    write = 0
    i = 0
    while i < n:
        ch = chars[i]
        j = i + 1
        while j < n and chars[j] == ch:
            j += 1
        count = j - i
        chars[write] = ch
        write += 1
        if count > 1:
            for digit in str(count):
                chars[write] = digit
                write += 1
        i = j
    del chars[write:]    
    return write

def move_zeros(nums):
    """Расширение. Нули переносятся в конец, порядок остальных сохраняется.

    Меняет список на месте и возвращает None.
    Время O(n), память O(1).
    """
    write = 0
    for x in nums:
        if x != 0:
            nums[write] = x
            write += 1
    for i in range(write, len(nums)):
        nums[i] = 0


def sorted_squares(nums):
    """LeetCode 977. Квадраты отсортированного по возрастанию списка за O(n).

    Самый большой квадрат стоит на одном из концов — поэтому заполняем
    результат с конца, сравнивая модули крайних элементов.
    """
    n = len(nums)
    result = [0] * n
    left, right = 0, n - 1
    for i in range(n - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            result[i] = nums[left] * nums[left]
            left += 1
        else:
            result[i] = nums[right] * nums[right]
            right -= 1
    return result