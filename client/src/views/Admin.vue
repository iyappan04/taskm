<template>
    <div class="relative">

        <Header />

        <!-- <div class="container mx-auto max-w-screen-xl px-6 pt-10 flex flex-row items-center gap-5">
        
            <router-link :to="{ name: 'dashboard' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">📌 My Tasks</router-link>

            <router-link :to="{ name: 'assigned' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">➡️ Assigned Tasks</router-link>

            <router-link :to="{ name: 'received' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">🎯 Received Tasks</router-link>

        </div> -->

        <!-- heightfix -->
        <div class="container mx-auto max-w-screen-xl px-6 pt-14">
            <h1 class="font-bold text-2xl">Admin Dashboard</h1>
        </div>

        <div class="container mx-auto max-w-screen-xl px-6 pb-20 flex flex-col gap-10" style="min-height: 70vh !important;">

            
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10 mt-10">

                    <div class="bg-black flex flex-col rounded-xl shadow-lg">
                       
                        <div class=" py-4 px-4 rounded-b-lg flex flex-col gap-2">

                            <h2 class="text-white text-center font-semibold text-sm">
                                    Total Users
                            </h2>

                             <h2 class="text-white text-center font-semibold text-xl">
                                {{ over_status.users }}
                            </h2>

                        </div>
                    </div>

                     <div class="bg-black flex flex-col rounded-xl shadow-lg">
                        <div class=" py-4 px-4 rounded-b-lg flex flex-col gap-2">

                            <h2 class="text-white text-center font-semibold text-sm">
                                    Total Tasks
                            </h2>

                             <h2 class="text-white text-center font-semibold text-xl">
                                 {{ over_status.tasks }}
                            </h2>

                        </div>
                    </div>

                     <!-- <div class="bg-black flex flex-col rounded-xl shadow-lg">
                        <div class=" py-4 px-4 rounded-b-lg flex flex-col gap-2">

                            <h2 class="text-white text-center font-semibold text-sm">
                                    In Progress Tasks
                            </h2>

                             <h2 class="text-white text-center font-semibold text-xl">
                                 {{ over_status.my_tasks_inprogress }}
                            </h2>

                        </div>
                    </div> -->

                    <!-- <div class="bg-black flex flex-col rounded-xl shadow-lg">
                        <div class=" py-4 px-4 rounded-b-lg flex flex-col gap-2">

                            <h2 class="text-white text-center font-semibold text-sm">
                                    Completed Tasks
                            </h2>

                             <h2 class="text-white text-center font-semibold text-xl">
                                {{ over_status.my_tasks_completed }}
                            </h2>

                        </div>
                    </div> -->


            </div>
            
        </div>
        
        <Footer />


    </div>

    
</template>


<script>

import Header from '@/components/Header.vue'
import Footer from '@/components/Footer.vue'
import axios from "axios"


export default {
    name: "Home",
    components: {
        Header,
        Footer,
    },

    created(){
        this.getOverallTasksStatus();
    },

    mounted(){

    },

    data() {
        return {
            over_status: "",
        }
    },
    methods: {

        async getOverallTasksStatus(){

            await axios.get(`${process.env.VUE_APP_ROOT_API}/admin_view/overall_status/`, {
                headers: {
                    Authorization: "Bearer "+ localStorage.getItem("token")
                },
            })
            .then((response)=>{
                // console.log(response);
                if(response.status == 200){
                    // console.log(response);
                    this.over_status = response.data
                }
                else{
                    console.log("Api error.");
                }
            })
            .catch((error)=>{
                console.log("error", error);
            })
        },

        
    }
}

</script>

<style scoped>

.heightfix {
  height: calc(100vh - 0px) !important;
}

</style>