<?php
session_start();
$conn = new mysqli("localhost", "root", "", "canteen_db");

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $food_id = $_POST['food_id'];

    $res = $conn->query("SELECT * FROM food_items WHERE id = $food_id");
    if ($res->num_rows > 0) {
        $food = $res->fetch_assoc();

        if (!isset($_SESSION['cart'])) {
            $_SESSION['cart'] = [];
        }

        if (isset($_SESSION['cart'][$food_id])) {
            $_SESSION['cart'][$food_id]['quantity'] += 1;
        } else {
            $_SESSION['cart'][$food_id] = [
                'name' => $food['name'],
                'price' => $food['price'],
                'quantity' => 1
            ];
        }
    }

    header("Location: menu.php");
    exit;
}
?>

