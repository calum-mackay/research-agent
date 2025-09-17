import React, { useState } from 'react';
import './styles/App.css';

function App() {
    const [query, setQuery] = useState('');

    const handleQueryChange = (newQuery) => {
        setQuery(newQuery); // Update the query state
    };

    const handleSubmit = async (event) => {
        event.preventDefault();
        console.log('Submitting query:', query); // Log the query being sent
        try {
            const response = await fetch('http://localhost:8000/query', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ query }),
            });

            const data = await response.json();
            if (response.ok) {
                console.log('Response from backend:', data.response);
                setQuery(''); // Clear the input field after successful submission
            } else {
                console.error('Error from backend:', data.detail);
            }
        } catch (error) {
            console.error('Network error:', error);
        }
    };

    return (
        <div className="App">
            <div className="centered-container">
                <h1>What would you like me to research?</h1>
                <form className="query-input-container" onSubmit={handleSubmit}>
                    <input
                        type="text"
                        value={query}
                        onChange={(e) => handleQueryChange(e.target.value)}
                        placeholder="Enter your query"
                        required
                    />
                    <button type="submit">&#8593;</button> {/* Upward arrow icon */}
                </form>
            </div>
        </div>
    );
}

export default App;