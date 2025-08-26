<template>
    

    <div>
        <!-- <Header /> -->
 
        <div class="container mx-auto max-w-screen-xl px-6 py-20 text-sm">
            <div class="flex flex-col items-center justify-center" style="min-height: 70vh !important;">
                <form class="w-full lg:w-[40%] flex flex-col gap-4" @submit.prevent="registerUser">
                    <h1 class="text-xl font-Mono font-bold">Register</h1>
                    <div class="flex flex-col gap-3">
                        <label for="username" class="font-Mono">Name</label>
                        <input type="text" v-model="userDetails.name" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                    </div>
                    <div class="flex flex-col gap-3">
                        <label for="email" class="font-Mono">Email</label>
                        <input type="email" v-model="userDetails.email" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                    </div>
                    <div class="flex flex-col gap-3">
                        <label for="password" class="font-Mono">Password</label>
                        <input type="password" id="password" v-model="userDetails.password" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                    </div>

                    <div class="text-xs py-3">
                            <input type="checkbox" @click="showPassword"> Show Password
                        </div>

                    <div>
                        <!-- <button class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg">Submit</button> -->
                         <button v-if="!loading" type="submit" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg">Register</button>
                         <button v-if="loading" disabled class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg">Loading...</button>

                    </div>
                    <div v-if="errorText" class="text-red-600 text-sm font-Mono">
                        <p>{{ errorText }}</p> 
                    </div>
                </form>

                <router-link :to="{ name: 'login'}" class="text-sm underline text-left py-10">Login Account ?</router-link>

            </div>
        </div>
        
        <Footer/>

    </div>

   

</template>


<script>

import axios from "axios"
// import Header from "@/components/Header.vue"
// import Footer from "@/components/Footer.vue"
import { mapGetters } from "vuex"


export default {

    name: "Register",
    components: {
        // Header,
        // Footer,
    },

    data() {
        return {
            errorText: "",
            userDetails: {
                name: "",
                email: "",
                password: ""
            },
            loading: false,
        }
    },

    computed: mapGetters('user', ["userInfo", "isAuthenticated"]),

    methods: {

        showPassword(){
            var x = document.getElementById("password");
            if (x.type === "password") {
                x.type = "text";
            } else {
                x.type = "password";
            }
        },

        async registerUser(){
            this.loading = true;
            await axios.post(`${process.env.VUE_APP_ROOT_API}/register/`,this.userDetails)
            .then((response)=>{
                this.loading = false;
                if(response.status === 200){
                    this.errorText = "User Register Succesfully."
                    setTimeout(()=>{
                        this.$router.push("/");
                    },1500)
                }
                else{
                    this.errorText = response.data.detail
                    setTimeout(()=>{
                        this.errorText = "";
                    },1500)
                }
            })
            .catch((error)=>{
                console.log(error);
                this.errorText = error.response.data.detail
                    setTimeout(()=>{
                        this.errorText = "";
                    },1500)
            })
        }
    }
}

</script>