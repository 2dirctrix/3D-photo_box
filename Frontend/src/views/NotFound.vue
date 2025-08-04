<template>
    <div class="not-found">
        <h1>404</h1>
        <p>찾으시는 파일이 존재하지 않거나 만료되었습니다.</p>
    </div>
</template>

<script setup>
</script>

<style scoped>
.not-found {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 80vh;
    text-align: center;
    font-family: 'Segoe UI', sans-serif;
}

.not-found h1 {
    font-size: 6rem;
    margin-bottom: 1rem;
    color: #ff5555;
}

.not-found p {
    font-size: 1.2rem;
    margin-bottom: 2rem;
    color: #666;
}

.home-btn {
    background-color: #007bff;
    color: #fff;
    padding: 0.6rem 1.2rem;
    border-radius: 5px;
    text-decoration: none;
}

.home-btn:hover {
    background-color: #0056b3;
}
</style>
