<template>
    <div class="container mx-auto max-w-screen-xl px-6 pt-10 flex flex-row items-center gap-5">
            
            <router-link :to="{ name: 'dashboard' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">📌 My Tasks</router-link>

            <router-link :to="{ name: 'assigned' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">➡️ Assigned Tasks</router-link>

            <router-link :to="{ name: 'received' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">🎯 Received Tasks</router-link>

        </div>
</template>

<script>
export default {
    name: "Title"
}
</script>