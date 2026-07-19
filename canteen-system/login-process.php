<?php
session_start();

$conn = new mysqli("localhost", "root", "", "canteen_db");

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $email = $_POST['email'];
    $password = $_POST['password'];

    // Check user exists
    $stmt = $conn->prepare("SELECT * FROM users WHERE email = ?");
    $stmt->bind_param("s", $email);
    $stmt->execute();
    $res = $stmt->get_result();

    if ($res->num_rows === 1) {
        $row = $res->fetch_assoc();

        if (password_verify($password, $row['password'])) {
            // ✅ Set session values
            $_SESSION['user_id'] = $row['id'];
            $_SESSION['name'] = $row['name']; // ✅ This line sets the name

            header("Location: menu.php"); // Redirect after login
            exit;
        } else {
            echo "❌ Incorrect password.";
        }
    } else {
        echo "❌ Email not found.";
    }

    $stmt->close();
}
?>

