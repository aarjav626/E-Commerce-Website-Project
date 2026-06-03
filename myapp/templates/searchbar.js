const searchBar = document.getElementById('search-bar');
const resultsContainer = document.getElementById('resultsContainer');

searchBar.addEventListener('input', (e) => {
    const query = e.target.value;

    // Only search if the user typed at least 2 characters
    if (query.length >= 2) {
        // Send a request to your Django URL
        fetch(`/search/?q=${query}`)
            .then(response => response.json()) // Expecting a JSON response from Django
            .then(data => {
                // Clear old results
                resultsContainer.innerHTML = '';
                
                // Loop through the data sent back by Django and add it to the page
                data.results.forEach(item => {
                    const li = document.createElement('li');
                    li.textContent = mydb.myapp_productitem.name; // assuming your item has a 'name'
                    resultsContainer.appendChild(li);
                });
            })
            .catch(error => console.error('Error fetching data:', error));
    }
});


