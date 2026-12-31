from api.controllers import Tax


def test_SimpleTax():
    # Arrange
    subtotal = 15
    delivery_fee = 3.50

    # Act
    tax = Tax.calculate(subtotal, delivery_fee)

    # Assert
    assert tax == 1.53
