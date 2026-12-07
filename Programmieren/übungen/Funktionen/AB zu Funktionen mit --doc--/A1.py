def sumsumsum(x, y):
    """
    Funktion bildet die Summe von x und y und x wird um zwei erhöht

    :param x:
    :type: int

    :param y:
    :type: int

    :return: aktuelle x-wert
    :rtype: float
    """
    while x + y < 50:
        x + y
        x += 2
    return x

print(sumsumsum(4,3))