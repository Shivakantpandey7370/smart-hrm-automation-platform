
const automationForm = document.getElementById("automationForm");

const runButton = document.getElementById("runButton");

const loading = document.getElementById("loading");

const statusMessage = document.getElementById("statusMessage");

const employeeDetails = document.getElementById("employeeDetails");

const extractionDetails = document.getElementById("extractionDetails");

const errorDetails = document.getElementById("errorDetails");


// Display automation status
function showStatus(message, type) {

    statusMessage.textContent = message;

    statusMessage.className = "status " + type;

}


// Reset previous result
function resetResult() {

    employeeDetails.classList.add("hidden");

    extractionDetails.classList.add("hidden");

    errorDetails.classList.add("hidden");

    document.getElementById("resultEmployeeId").textContent = "";

    document.getElementById("resultFirstName").textContent = "";

    document.getElementById("resultLastName").textContent = "";

    document.getElementById("totalEmployees").textContent = "";

    document.getElementById("csvFile").textContent = "";

    document.getElementById("failedStep").textContent = "";

}


// Display inserted employee details
function displayEmployee(employee) {

    document.getElementById("resultEmployeeId").textContent =
        employee.employee_id;

    document.getElementById("resultFirstName").textContent =
        employee.first_name;

    document.getElementById("resultLastName").textContent =
        employee.last_name;

    employeeDetails.classList.remove("hidden");

}


// Handle form submission
automationForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    if (runButton.disabled) {

        return;

    }

    resetResult();


    // Collect input values
    const requestData = {

        username: document.getElementById("username").value.trim(),

        password: document.getElementById("password").value,

        first_name: document.getElementById("first_name").value.trim(),

        last_name: document.getElementById("last_name").value.trim(),

        employee_id: document.getElementById("employee_id").value.trim()

    };


    // Validate input fields
    if (
        !requestData.username ||
        !requestData.password ||
        !requestData.first_name ||
        !requestData.last_name ||
        !requestData.employee_id
    ) {

        showStatus("All fields are required.", "error");

        return;

    }


    // Start loading state
    runButton.disabled = true;

    runButton.textContent = "Running Automation...";

    loading.classList.remove("hidden");

    showStatus("Automation is running...", "running");


    try {

        // Send POST request to FastAPI
        const response = await fetch("/api/automation/run", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(requestData)

        });


        // Handle HTTP errors
        if (!response.ok) {

            if (response.status === 422) {

                throw new Error(
                    "Invalid input. Please check all fields."
                );

            }

            throw new Error(
                "Server error. HTTP status: " + response.status
            );

        }


        // Convert response to JavaScript object
        const result = await response.json();


        // Display verified employee details
        if (result.inserted_employee) {

            displayEmployee(result.inserted_employee);

        }


        // Display extraction summary if CSV was saved
        if (result.csv_file) {

            document.getElementById("totalEmployees").textContent =
                result.total_employees;

            document.getElementById("csvFile").textContent =
                result.csv_file;

            extractionDetails.classList.remove("hidden");

        }


        // Check automation result
        if (result.success) {

            showStatus(
                result.message,
                "success"
            );

        } else {

            showStatus(
                result.message || "Automation failed.",
                "error"
            );

            document.getElementById("failedStep").textContent =
                result.failed_step || "Unknown";

            errorDetails.classList.remove("hidden");

        }

    } catch (error) {

        showStatus(
            error.message || "Unable to connect to the server.",
            "error"
        );

    } finally {

        // Restore button and hide loading indicator
        runButton.disabled = false;

        runButton.textContent = "Run Automation";

        loading.classList.add("hidden");

    }

});


