<template>
   
    <div>

        <!-- <Header /> -->
    
        <div class="container mx-auto max-w-screen-xl px-6 py-20">

            <div class="flex flex-col items-center justify-center" style="min-height: 70vh !important;">
 
                <form class="w-full lg:w-[40%] flex flex-col gap-4" @submit.prevent="login">
                    <h1 class="text-xl font-Mono font-bold">Login</h1>
                    <div class="flex flex-col gap-3">
                        <label for="email" class="font-Mono text-sm">Email</label>
                        <input type="email" id="email" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                    </div>
                    <div class="flex flex-col gap-3 w-full">
                        <label for="password" class="font-Mono text-sm">Password</label>
                        <div class="flex items-center gap-2 w-full relative">
                            <input type="password" id="password" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg w-full" required>
                            
                            <!-- <img width="15" height="15" class="absolute right-4" src="https://img.icons8.com/fluency-systems-regular/50/hide.png" alt="hide"/>

                            <img width="15" height="15" class="absolute right-4" src="https://img.icons8.com/fluency-systems-regular/50/visible.png" alt="visible"/> -->

                        </div>

                        <div class="text-xs py-3">
                            <input type="checkbox" @click="showPassword"> Show Password
                        </div>

                    </div>
                    <div>
                        <button v-if="!loading" type="submit" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg">Login</button>
                         <button v-if="loading" disabled class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg">Loading...</button>
                    </div>
                    <div v-if="errorText" class="text-red-600 text-sm font-Mono">
                    <p>{{ errorText }}</p> 
                    </div>
                </form>

                <router-link :to="{ name: 'register'}" class="text-sm underline text-left py-10">Register Account ?</router-link>

            </div>

            

        </div>
        
        <!-- <Footer/> -->

    </div>
    

</template>


<script>

import { mapGetters, mapActions } from "vuex"
// import Header from "@/components/Header.vue"
// import Footer from "@/components/Footer.vue"


export default {
    name: "Login",
    components: {
        // Header,
        // Footer,
    },


    data() {
        return {
            errorText: "",
            loading: false,
            // userDetails: {
            //     email: "",
            //     password: ""
            // },
        }
    },

    computed: mapGetters('user', ["userInfo", "isAuthenticated"]),

    methods: {

        ...mapActions('user', ["loginUser"]),

        showPassword(){
            var x = document.getElementById("password");
            if (x.type === "password") {
                x.type = "text";
            } else {
                x.type = "password";
            }
        },

        async login(){

            this.loading = true;

            let userDetails = {
                username: document.getElementById("email").value,
                password:  document.getElementById("password").value,
            }

            await this.loginUser(userDetails);

            // setTimeout(()=>{

                if(this.isAuthenticated == true){
                    this.loading = false;
                    this.errorText = "Login success.";
                    setTimeout(() => {
                        if(this.userInfo.isAdmin){
                            this.$router.push("/admin");
                        }
                        else{
                            this.$router.push("/dashboard");
                        }
                    }, 1000);   
                }
                else{
                    this.loading = false;
                    this.errorText = "Invalid Credentials";
                }
                setTimeout(() => {
                    this.loading = false;
                    this.errorText = "";
                }, 3000);

            // }, 1000)
            
        }
    }
}

</script>