$apiKey = "AIzaSyDNaHmKAnoUqNUwFobrMzf69MqptduSUWw"
$url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=$apiKey"
$body = @{
    contents = @(
        @{
            parts = @(
                @{ text = "Hello" }
            )
        }
    )
} | ConvertTo-Json -Depth 5

Write-Host "Testing API Key..."
try {
    $response = Invoke-RestMethod -Uri $url -Method Post -Body $body -ContentType "application/json"
    Write-Host "Success!"
    Write-Host $response.candidates[0].content.parts[0].text
} catch {
    Write-Host "Error:"
    Write-Host $_.Exception.Message
    Write-Host $_.ErrorDetails.Message
}
