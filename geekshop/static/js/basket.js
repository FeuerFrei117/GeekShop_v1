window.onload = function () {
    $('.basket_list').on('click', 'input[type="number"]', function (event) {
        event.preventDefault();
        let t_href = event.target;

        $.ajax({
            url: "/baskets/edit/" + t_href.name + "/" + t_href.value + "/",
            success: function (data) {
                $('.basket_list').html(data.result)
            }
        });
    })

    $('.card_add_basket').on('click', 'button', function (event) {
        event.preventDefault();
        let product_id = $(this).val();

        $.ajax({
            url: "/baskets/add/" + product_id + "/",
            success: function () {
                alert('Товар добавлен в корзину.')
            },
            error: function () {
                alert('Произошла ошибка, товар не добавлен в корзину.')
            }
        });
    })
}