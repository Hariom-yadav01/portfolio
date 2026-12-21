<?php
// 1. Force error reporting so we can see GCP-specific errors
ini_set('display_errors', 1);
error_reporting(E_ALL);

// 2. Database credentials
$host = "127.0.0.1"; // Using the IP instead of 'localhost' is more stable on VMs
$user = "admin";
$password = "Admin@1234";
$dbname = "portfolio_db";

try {
    // 3. Create a PDO connection
    $dsn = "mysql:host=$host;dbname=$dbname;charset=utf8mb4";
    $options = [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES   => false,
    ];
    
    $pdo = new PDO($dsn, $user, $password, $options);

    // 4. Capture Form Data
    if ($_SERVER["REQUEST_METHOD"] == "POST") {
        $name = $_POST['name'] ?? 'Anonymous';
        $email = $_POST['email'] ?? 'No Email';
        $message = $_POST['message'] ?? 'No Message';

        // 5. Prepare and Execute SQL (matching your exact column names)
        $sql = "INSERT INTO contact_messages (name, email, message) VALUES (?, ?, ?)";
        $stmt = $pdo->prepare($sql);
        
        if ($stmt->execute([$name, $email, $message])) {
            echo "<script>
                    alert('Message successfully saved to GCP Database!');
                    window.location.href = 'index.html';
                  </script>";
        }
    }

} catch (PDOException $e) {
    // This will catch "Access Denied" or "Connection Refused"
    die("GCP Connection Error: " . $e->getMessage());
}
?>