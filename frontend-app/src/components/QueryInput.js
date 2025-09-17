import React from 'react';
import './QueryInput.css'; // Add a CSS file for styling

const QueryInput = ({ query, onQueryChange, onSubmit }) => {
    const handleChange = (event) => {
        onQueryChange(event.target.value); // Update the query in App.js
    };

    const handleSubmit = (event) => {
        event.preventDefault();
        onSubmit(); // Trigger the submit handler in App.js
    };

    return (
        <form onSubmit={handleSubmit} className="query-input-container">
            <div className="input-wrapper">
                <input
                    type="text"
                    value={query} // Controlled input from App.js
                    onChange={handleChange}
                    placeholder="Enter your query"
                    className="query-input"
                    required
                />
                <button type="submit" className="send-button">
                    &#8593; {/* Upward arrow icon */}
                </button>
            </div>
        </form>
    );
};

export default QueryInput;