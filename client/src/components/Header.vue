<template>

    <div>

        <div class="bg-black sticky top-0 z-50">

            <div class="container mx-auto max-w-screen-xl">
                <div class="flex flex-col lg:flex-row lg:items-center justify-between px-6 py-6 gap-4">

                    <div class="flex flex-row items-center justify-between w-full">

                        <div class="flex flex-row gap-2 items-center">
                            <!-- <div>
                                <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="currentColor" class="bi bi-projector-fill text-white" viewBox="0 0 16 16">
                                <path d="M2 4a2 2 0 0 0-2 2v3a2 2 0 0 0 2 2 1 1 0 0 0 1 1h1a1 1 0 0 0 1-1h6a1 1 0 0 0 1 1h1a1 1 0 0 0 1-1 2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm.5 2h4a.5.5 0 0 1 0 1h-4a.5.5 0 0 1 0-1M14 7.5a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0m-12 1a.5.5 0 0 1 .5-.5h4a.5.5 0 0 1 0 1h-4a.5.5 0 0 1-.5-.5"/>
                                </svg>
                            </div> -->
                            📨
                            <router-link to="/" class="text-white text-sm font-Mono font-bold">Taskm</router-link>
                        </div>

                        <div class="flex flex-row items-center gap-3">
                            
                            <!-- <router-link to="/cards" class="lg:hidden">
                            <div class="relative mx-2">
                                <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="currentColor"
                                    class="bi bi-bag text-white" viewBox="0 0 16 16">
                                    <path
                                        d="M8 1a2.5 2.5 0 0 1 2.5 2.5V4h-5v-.5A2.5 2.5 0 0 1 8 1m3.5 3v-.5a3.5 3.5 0 1 0-7 0V4H1v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V4zM2 5h12v9a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1z" />
                                </svg>
                                <p
                                    class="absolute -top-1 -right-2 text-black bg-white rounded-full p-[5px] text-[8px] w-4 h-4 flex items-center justify-center">
                                    {{ this.products.length }}</p>  
                            </div>
                            </router-link> -->

                             <router-link v-if="this.userInfo.isAdmin" class="text-white text-xs lg:hidden" :to="{ name: 'dashboard' }">Tasks</router-link>

                        
                            <div @click="openMenuPopup" class="lg:hidden cursor-pointer">
                                <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="currentColor"
                                class="bi bi-person text-white" viewBox="0 0 16 16">
                                <path
                                    d="M8 8a3 3 0 1 0 0-6 3 3 0 0 0 0 6m2-3a2 2 0 1 1-4 0 2 2 0 0 1 4 0m4 8c0 1-1 1-1 1H3s-1 0-1-1 1-4 6-4 6 3 6 4m-1-.004c-.001-.246-.154-.986-.832-1.664C11.516 10.68 10.289 10 8 10c-2.29 0-3.516.68-4.168 1.332-.678.678-.83 1.418-.832 1.664z" />
                                </svg>
                            </div>

                        </div>
                    </div>

                            <div class="lg:hidden" v-if="this.menuPopup" @click.self="this.menuPopup = false">

                                <div v-if="this.isAuthenticated == true" class="rounded-lg bg-black px-4 py-2 flex flex-col gap-2">
                                    <router-link v-if="!this.userInfo.isAdmin" to="/dashboard" class="text-white text-lg font-Mono text-sm font-medium">{{ this.userInfo.name }}</router-link>

                                    <router-link v-if="this.userInfo.isAdmin" to="/admin" class="text-white text-lg font-Mono text-sm font-medium">{{ this.userInfo.name }}</router-link>

                                    <!-- <template v-if="this.userInfo.isAdmin">
                                        <router-link to="/admin" class="text-white text-lg font-Mono text-sm font-medium">Admin Page</router-link> 
                                    </template> -->
                                      <template v-if="this.userInfo.isAdmin">
                                        <router-link to="/dashboard" class="text-white text-lg font-Mono text-sm font-medium">Your Tasks</router-link> 
                                    </template>

                                    <button @click="logoutPopup = 'logout'" class="text-white text-lg font-Mono text-sm font-medium text-left">Logout</button>
                                </div>
                                <!-- <div v-else class="rounded-lg bg-black px-4 py-2 flex flex-col gap-2">
                                    <a href="/register" class="text-white text-lg font-Mono text-sm font-medium">Register</a>
                                    <a href="/login" class="text-white text-lg font-Mono text-sm font-medium">Login</a>
                                </div> -->
                            </div>

                    <div class="hidden lg:flex flex-col lg:flex-row items-center gap-10">

                        <router-link v-if="this.userInfo.isAdmin" class="text-white text-xs" :to="{ name: 'admin' }">Dashboard</router-link>

                        <router-link v-if="this.userInfo.isAdmin" class="text-white text-xs" :to="{ name: 'dashboard' }">Tasks</router-link>
                        
                        <div class="relative">
                            <div @click="openMenuPopup" class="cursor-pointer">
                                <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="currentColor"
                                class="bi bi-person text-white" viewBox="0 0 16 16">
                                <path
                                    d="M8 8a3 3 0 1 0 0-6 3 3 0 0 0 0 6m2-3a2 2 0 1 1-4 0 2 2 0 0 1 4 0m4 8c0 1-1 1-1 1H3s-1 0-1-1 1-4 6-4 6 3 6 4m-1-.004c-.001-.246-.154-.986-.832-1.664C11.516 10.68 10.289 10 8 10c-2.29 0-3.516.68-4.168 1.332-.678.678-.83 1.418-.832 1.664z" />
                                </svg>
                            </div>
                            <div v-if="this.menuPopup" @click.self="this.menuPopup = false">
                                <div v-if="this.isAuthenticated == true" class="absolute top-12 right-0 w-[200px] rounded-lg bg-black px-4 py-2 flex flex-col gap-2">
                                     <router-link v-if="!this.userInfo.isAdmin" to="/dashboard" class="text-white text-lg font-Mono text-sm font-medium">{{ this.userInfo.name }}</router-link>

                                    <router-link v-if="this.userInfo.isAdmin" to="/admin" class="text-white text-lg font-Mono text-sm font-medium">{{ this.userInfo.name }}</router-link>

                                    <template v-if="this.userInfo.isAdmin">
                                        <router-link to="/dashboard" class="text-white text-lg font-Mono text-sm font-medium">Your Tasks</router-link> 
                                    </template>
                                    <button @click="logoutPopup = 'logout'" class="text-white text-lg font-Mono text-sm font-medium text-left">Logout</button>
                                </div>
                                <div v-else class="absolute top-12 right-0 w-[200px] rounded-lg bg-black px-4 py-2 flex flex-col gap-2">
                                    <a href="/register" class="text-white text-lg font-Mono text-sm font-medium">Register</a>
                                    <a href="/login" class="text-white text-lg font-Mono text-sm font-medium">Login</a>
                                </div>
                            </div>
                        </div>
                        
                    </div>

                </div>
            </div>

            

        </div>  

         <div class="fixed top-0 z-50 w-full h-full bg-gray-500 bg-opacity-50 flex items-center justify-center" v-if="logoutPopup != null">

            <div @click.self="logoutPopup = null" class="w-[30%] bg-white px-6 py-6 relative rounded-lg overflow-auto flex flex-col gap-5">
                
                <div> 
                    <div>
                        <h1 class="font-bold text-center">Are you want to logout?</h1>
                    </div>
                </div>

                
                <!-- deleteTask -->
                <!-- <div v-if="taskData == ''" class="text-center">
                    Loading...
                </div> -->

                 <div class="flex items-center justify-center gap-5">
                        <button @click="logoutRouter" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">Logout</button>
                          <button @click="logoutPopup = null" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">No</button>
                </div>

                <!-- <div v-if="errorText" class="text-red-600 text-sm font-Mono text-center">
                    <p>{{ errorText }}</p> 
                </div> -->

                <!-- <div class="absolute top-6 right-6 cursor-pointer" @click="this.logoutPopup = null">
                    <p class="text-black font-bold text-base">x</p>
                </div> -->
            </div>
        </div>

    </div>


</template>

<script>
import { mapGetters, mapActions } from "vuex"
import axios from "axios"

export default {
    name: "Header",
    data(){
        return{
            menuPopup: false,
            logoutPopup: null
        }
    },
    computed: {
        ...mapGetters('user', ["userInfo", "isAuthenticated"]),
    },
    methods: {

        ...mapActions('user', ['logout']),

        logoutRouter(){
            this.logout();
            setTimeout(() => {
                this.$router.push('/');
            }, 500);
        },

        openMenuPopup(){
            if(this.menuPopup === false){
                this.menuPopup = true;
            }
            else{
                this.menuPopup = false; 
            }  
        }
    }
}

</script>

<style></style>