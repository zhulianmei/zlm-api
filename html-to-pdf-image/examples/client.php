<?php
$op = $argv[1];
$host = getenv('RAPIDAPI_HOST');
$key = getenv('RAPIDAPI_KEY');
if (!$host || !$key) throw new RuntimeException('Set RAPIDAPI_HOST and RAPIDAPI_KEY');
$query = in_array($op, ['templates', 'templates/invoice-01'], true);
$c = curl_init("https://$host/v1/$op");
curl_setopt_array($c, [
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 35,
    CURLOPT_HTTPHEADER => ["X-RapidAPI-Key: $key", "X-RapidAPI-Host: $host", "Content-Type: application/json"],
    CURLOPT_HEADERFUNCTION => function ($c, $line) {
        if (stripos($line, 'X-Doc-Warnings:') === 0 && trim(substr($line, 15))) fwrite(STDERR, $line);
        return strlen($line);
    }
]);
if (!$query) {
    $payload = file_get_contents("$op.json");
    if ($payload === false) throw new RuntimeException('Missing JSON file');
    curl_setopt($c, CURLOPT_POSTFIELDS, $payload);
}
$data = curl_exec($c);
if ($data === false) throw new RuntimeException(curl_error($c));
$status = curl_getinfo($c, CURLINFO_HTTP_CODE);
if ($status !== 200) throw new RuntimeException("HTTP $status $data");
if ($query) { echo $data, PHP_EOL; exit; }
$type = explode(';', curl_getinfo($c, CURLINFO_CONTENT_TYPE))[0];
if ($type === 'application/json') {
    $json = json_decode($data, true, 512, JSON_THROW_ON_ERROR);
    $type = $json['content_type'];
    if ($json['warnings']) fwrite(STDERR, implode(' ', $json['warnings']).PHP_EOL);
    $data = base64_decode($json['base64'], true);
    if ($data === false) throw new RuntimeException('Invalid Base64');
}
$ext = match ($type) {
    'application/pdf' => 'pdf', 'image/png' => 'png', 'image/jpeg' => 'jpeg', 'image/webp' => 'webp'
};
if (file_put_contents("$op.$ext", $data) === false) throw new RuntimeException('Save failed');
echo "$op.$ext", PHP_EOL;
