# CodeCraftHub API Test Script
# This script uses PowerShell's Invoke-RestMethod (similar to curl) to test all endpoints.

$baseUrl = "http://127.0.0.1:5000/api/courses"

Write-Host "--- 1. Testing POST (Add Course) ---" -ForegroundColor Cyan
$courseData = @{
    name = "REST API Basics"
    description = "Learn how to build and test REST APIs using Flask."
    target_date = "2026-12-31"
    status = "Not Started"
} | ConvertTo-Json

try {
    $newCourse = Invoke-RestMethod -Uri $baseUrl -Method Post -Body $courseData -ContentType "application/json"
    Write-Host "Success! Created course with ID: $($newCourse.id)" -ForegroundColor Green
    $courseId = $newCourse.id
} catch {
    Write-Host "Error in POST: $($_.Exception.Message)" -ForegroundColor Red
    exit
}

Write-Host "`n--- 2. Testing GET (All Courses) ---" -ForegroundColor Cyan
$allCourses = Invoke-RestMethod -Uri $baseUrl -Method Get
Write-Host "Total courses found: $($allCourses.Count)" -ForegroundColor Green

Write-Host "`n--- 3. Testing GET (Specific Course) ---" -ForegroundColor Cyan
$foundCourse = Invoke-RestMethod -Uri "$baseUrl/$courseId" -Method Get
Write-Host "Found Course Name: $($foundCourse.name)" -ForegroundColor Green

Write-Host "`n--- 4. Testing PUT (Update Course) ---" -ForegroundColor Cyan
$updateData = @{
    status = "In Progress"
} | ConvertTo-Json
$updatedCourse = Invoke-RestMethod -Uri "$baseUrl/$courseId" -Method Put -Body $updateData -ContentType "application/json"
Write-Host "New Status: $($updatedCourse.status)" -ForegroundColor Green

Write-Host "`n--- 5. Testing DELETE (Remove Course) ---" -ForegroundColor Cyan
$deleteResponse = Invoke-RestMethod -Uri "$baseUrl/$courseId" -Method Delete
Write-Host "Message: $($deleteResponse.message)" -ForegroundColor Green

Write-Host "`n--- 6. Testing Error Cases ---" -ForegroundColor Cyan
# Testing missing field
try {
    Invoke-RestMethod -Uri $baseUrl -Method Post -Body (@{name="Incomplete"} | ConvertTo-Json) -ContentType "application/json"
} catch {
    Write-Host "Correctly caught error for missing fields: $($_.Exception.Message)" -ForegroundColor Yellow
}

Write-Host "`nTests Completed!" -ForegroundColor Cyan
