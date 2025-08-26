<template>
    <div class="relative">

        <Header />


        <div class="container mx-auto max-w-screen-xl px-6 pt-10 flex flex-row items-center gap-5">
            <!-- <h1 class="font-bold text-2xl">Your Tasks</h1> -->
            <router-link :to="{ name: 'dashboard' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">📌 My Tasks</router-link>

            <router-link :to="{ name: 'assigned' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">➡️ Assigned Tasks</router-link>

            <router-link :to="{ name: 'received' }" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">🎯 Received Tasks</router-link>

        </div>

        <!-- heightfix -->
        <div class="container mx-auto max-w-screen-xl px-6 pt-5">
            <h1 class="font-bold text-2xl">Assigned Tasks</h1>
        </div>

        <div class="container mx-auto max-w-screen-xl px-6 pb-4 flex flex-col gap-10" style="min-height: 70vh !important;">

            

            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10 mt-10">

                    <div class="bg-black flex flex-col rounded-xl shadow-lg">
                       
                        <div class=" py-4 px-4 rounded-b-lg flex flex-col gap-2">

                            <h2 class="text-white text-center font-semibold text-sm">
                                    Total Tasks
                            </h2>

                             <h2 class="text-white text-center font-semibold text-xl">
                                {{ over_status.my_tasks }}
                            </h2>

                        </div>
                    </div>

                     <div class="bg-black flex flex-col rounded-xl shadow-lg">
                        <div class=" py-4 px-4 rounded-b-lg flex flex-col gap-2">

                            <h2 class="text-white text-center font-semibold text-sm">
                                    Pending Tasks
                            </h2>

                             <h2 class="text-white text-center font-semibold text-xl">
                                 {{ over_status.my_tasks_pending }}
                            </h2>

                        </div>
                    </div>

                     <div class="bg-black flex flex-col rounded-xl shadow-lg">
                        <div class=" py-4 px-4 rounded-b-lg flex flex-col gap-2">

                            <h2 class="text-white text-center font-semibold text-sm">
                                    In Progress Tasks
                            </h2>

                             <h2 class="text-white text-center font-semibold text-xl">
                                 {{ over_status.my_tasks_inprogress }}
                            </h2>

                        </div>
                    </div>

                    <div class="bg-black flex flex-col rounded-xl shadow-lg">
                        <div class=" py-4 px-4 rounded-b-lg flex flex-col gap-2">

                            <h2 class="text-white text-center font-semibold text-sm">
                                    Completed Tasks
                            </h2>

                             <h2 class="text-white text-center font-semibold text-xl">
                                {{ over_status.my_tasks_completed }}
                            </h2>

                        </div>
                    </div>


            </div>
            
            <div class="flex justify-end">
                <button class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" @click="addTaskpopup = true">Assign Task</button>
            </div>

            <div class="pb-10">
                <div class="relative overflow-x-auto shadow-md sm:rounded-lg">
                    <table class="w-full text-sm text-left rtl:text-right text-gray-500 dark:text-gray-400">
                        <thead class="text-xs text-gray-700 uppercase bg-gray-200">
                            <tr>
                                <th scope="col" class="px-6 py-4">
                                    No
                                </th>
                                <th scope="col" class="px-6 py-4">
                                    Title
                                </th>
                                <th scope="col" class="px-6 py-4">
                                    Description
                                </th>
                                <th scope="col" class="px-6 py-4">
                                    Status
                                </th>
                                <th class="px-6 py-4">
                                    Edit
                                </th>
                                 <th class="px-6 py-4">
                                    Delete
                                </th>
                                  <th class="px-6 py-4">
                                    Assigned to
                                </th>
                            </tr>
                        </thead>
                        <tbody class="overflow-y-auto">
                            <!-- {{ tasks.data }} -->
                            <tr class="border-b border-gray-200 hover:bg-gray-50" v-for="(task, index) in tasks" :key="task">
                                <th scope="row" class="px-6 py-4 font-medium text-gray-900 whitespace-nowrap">
                                    {{ index+1 }}
                                </th>
                                <td class="px-6 py-4 text-gray-900">
                                    {{ task.title }}
                                </td>
                                <td class="px-6 py-4 text-gray-900">
                                    {{ task.description }}
                                </td>
                                <td class="px-6 py-4 text-gray-900">
                                    <span class="px-2 py-1 rounded-lg" v-if="task.status == 'Completed'" :class="{ 'bg-green-200': task.status == 'Completed' }"> {{ task.status }} </span>
                                    <span class="px-2 py-1 rounded-lg" v-if="task.status == 'In Progress'" :class="{ 'bg-yellow-200': task.status == 'In Progress' }"> {{ task.status }} </span>
                                    <span class="px-2 py-1 rounded-lg" v-if="task.status == 'Pending'" :class="{ 'bg-red-200': task.status == 'Pending' }"> {{ task.status }} </span>
                                </td>
                                <td class="px-6 py-4 text-gray-900">
                                    <button class="bg-gray-300 rounded-lg px-2 py-1" @click="updateTaskPopup=task.id, getTask(task.id)">Edit</button>
                                </td>
                                <td class="px-6 py-4 text-gray-900">
                                    <button class="bg-gray-300 rounded-lg px-2 py-1" @click="deleteTaskPopup = task.id">Delete</button>
                                </td>
                                 <td class="px-6 py-4 text-gray-900">
                                    {{ task.assigned.name }}
                                </td>
                            </tr>

                            <tr class="border-b border-gray-200 hover:bg-gray-50" v-if="tasks.length == 0">
                                <td class="px-6 py-4 text-gray-900 text-center" colspan="7">
                                    No tasks
                                </td>
                            </tr>
                         
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
            

        <div class="fixed top-0 z-50 w-full h-full bg-gray-500 bg-opacity-50 flex items-center justify-center" v-if="addTaskpopup">

            <div @click.self="addTaskpopup = false" class="w-[40%] bg-white px-6 py-6 relative rounded-lg overflow-auto flex flex-col gap-5">
                
                <div> 
                    <div>
                        <h1 class="font-bold">Assign Task</h1>
                    </div>
                </div>

                 <form class="w-full flex flex-col gap-4" @submit.prevent="createTask">
                    <div class="flex flex-col gap-3">
                        <label for="title" class="font-Mono text-sm">Title</label>
                        <input type="text" id="title" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                    </div>
                    <div class="flex flex-col gap-3">
                        <label for="Description" class="font-Mono text-sm">Description</label>
                        <textarea id="description" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                        </textarea>
                    </div>
                    
                     <div class="flex flex-col gap-3">
                        <label for="Assign" class="font-Mono text-sm">Assign to</label>
                        <!-- <textarea id="description" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                        </textarea> -->
                        <select id="assign" required class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg text-sm">
                            <option v-for="user in users" :key="user" :value="user.id">{{ user.name }}</option>
                             <!-- <option :selected="taskData.status == 'In Progress'" value="In Progress">In Progress</option>
                              <option :selected="taskData.status == 'Completed'" value="Completed">Completed</option> -->
                        </select>
                    </div>

                    <div>
                        <button class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">Assign Task</button>
                    </div>


                    <div v-if="errorText" class="text-red-600 text-sm font-Mono">
                        <p>{{ errorText }}</p> 
                    </div>
                </form>
               

                <div class="absolute top-6 right-6 cursor-pointer" @click="this.addTaskpopup = false">
                    <p class="text-black font-bold text-base">x</p>
                </div>
            </div>
        </div>


        <div class="fixed top-0 z-50 w-full h-full bg-gray-500 bg-opacity-50 flex items-center justify-center" v-if="updateTaskPopup != null">

            <div @click.self="updateTaskPopup = null" class="w-[40%] bg-white px-6 py-6 relative rounded-lg overflow-auto flex flex-col gap-5">
                
                <div> 
                    <div>
                        <h1 class="font-bold">Edit Task</h1>
                    </div>
                </div>

                <div v-if="taskData == ''" class="text-center">
                    Loading...
                </div>

                 <form v-if="taskData != ''" class="w-full flex flex-col gap-4" @submit.prevent="updateTask">
                    <div class="flex flex-col gap-3">
                        <label for="title" class="font-Mono text-sm">Title</label>
                        <input type="text" v-model="taskData.title" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                    </div>
                    <div class="flex flex-col gap-3">
                        <label for="Description" class="font-Mono text-sm">Description</label>
                        <textarea id="description" v-model="taskData.description" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                        </textarea>
                    </div>

                     <div class="flex flex-col gap-3">
                        <label for="Description" class="font-Mono text-sm">Status</label>
                        <!-- <textarea id="description" v-model="taskData.description" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required> -->
                        <select v-model="taskData.status" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg">
                            <option :selected="taskData.status == 'Pending'" value="Pending">Pending</option>
                             <option :selected="taskData.status == 'In Progress'" value="In Progress">In Progress</option>
                              <option :selected="taskData.status == 'Completed'" value="Completed">Completed</option>
                        </select>
                       
                    </div>

                    <div class="flex flex-col gap-3">
                        <label for="Assign" class="font-Mono text-sm">Assign to</label>
                        <!-- <textarea id="description" class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg" required>
                        </textarea> -->
                        <select v-model="taskData.assignee" required class="px-2 py-1.5 border-2 outline-none font-Mono rounded-lg text-sm">
                            <option v-for="user in users" :selected="taskData.assignee == user.id" :key="user" :value="user.id">{{ user.name }}</option>
                             <!-- <option :selected="taskData.status == 'In Progress'" value="In Progress">In Progress</option>
                              <option :selected="taskData.status == 'Completed'" value="Completed">Completed</option> -->
                        </select>
                    </div>


                    <div>

                        <button class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">Edit Task</button>
                    </div>
                    <div v-if="errorText" class="text-red-600 text-sm font-Mono">
                        <p>{{ errorText }}</p> 
                    </div>
                </form>
               

                <div class="absolute top-6 right-6 cursor-pointer" @click="this.updateTaskPopup = null">
                    <p class="text-black font-bold text-base">x</p>
                </div>
            </div>
        </div>


        <div class="fixed top-0 z-50 w-full h-full bg-gray-500 bg-opacity-50 flex items-center justify-center" v-if="deleteTaskPopup != null">

            <div @click.self="deleteTaskPopup = null" class="w-[30%] bg-white px-6 py-6 relative rounded-lg overflow-auto flex flex-col gap-5">
                
                <div> 
                    <div>
                        <h1 class="font-bold text-center">Are you want to delete task?</h1>
                    </div>
                </div>

                
                <!-- deleteTask -->
                <!-- <div v-if="taskData == ''" class="text-center">
                    Loading...
                </div> -->

                 <div class="flex items-center justify-center gap-5">
                        <button @click="deleteTask" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">Delete Task</button>
                          <button @click="deleteTaskPopup = null" class="font-Mono bg-black px-4 py-1.5 text-white text-xs rounded-lg" type="submit">No</button>
                </div>

                <div v-if="errorText" class="text-red-600 text-sm font-Mono text-center">
                    <p>{{ errorText }}</p> 
                </div>

                <!-- <div class="absolute top-6 right-6 cursor-pointer" @click="this.deleteTaskPopup = null">
                    <p class="text-black font-bold text-base">x</p>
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
import { mapGetters } from "vuex";

export default {
    name: "Home",
    components: {
        Header,
        Footer,
    },

    created(){
        this.getTasks();
        this.getOverallTasksStatus();
        this.getUsers();
    },

    mounted(){

    },

    computed: mapGetters('user', ["userInfo", "isAuthenticated"]),

    data() {
        return {
            tasks: [],
            addTaskpopup: false, 
            updateTaskPopup: null,
            errorText: "", 
            taskData: "", 
            over_status: "",
            deleteTaskPopup: null,
            users: []
        }
    },
    methods: {

        async getUsers(){
            await axios.get(`${process.env.VUE_APP_ROOT_API}/users/`, {
                headers: {
                    Authorization: "Bearer "+ localStorage.getItem("token")
                },
            })
            .then((response)=>{
                // console.log(response);
                if(response.status == 200){
                    // console.log(response);
                    this.users = response.data.data
                }
                else{
                    console.log("Api error.");
                }
            })
            .catch((error)=>{
                console.log("error", error);
            })
        },

        async getOverallTasksStatus(){
            await axios.get(`${process.env.VUE_APP_ROOT_API}/assigned/overall_status/`, {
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

        async getTasks(){
            await axios.get(`${process.env.VUE_APP_ROOT_API}/assigned/get_my_tasks/`, {
                headers: {
                    Authorization: "Bearer "+ localStorage.getItem("token")
                },
            })
            .then((response)=>{
                // console.log(response);
                if(response.status == 200){
                    // console.log(response);
                    this.tasks = response.data.data
                }
                else{
                    console.log("Api error.");
                }
            })
            .catch((error)=>{
                console.log("error", error);
            })
        },

        async getTask(id){
            await axios.get(`${process.env.VUE_APP_ROOT_API}/assigned/task/${id}`, {
                headers: {
                    Authorization: "Bearer "+ localStorage.getItem("token")
                },
            })
            .then((response)=>{
                // console.log(response);
                if(response.status == 200){
                    // console.log(response);
                    this.taskData = response.data
                }
                else{
                    console.log("Api error.");
                }
            })
            .catch((error)=>{
                console.log("error", error);
            })
        },

        async createTask(){


            let data = {
                title: document.getElementById("title").value,
                description: document.getElementById("description").value,
                assignee: document.getElementById("assign").value
            }


            await axios.post(`${process.env.VUE_APP_ROOT_API}/assigned/create/task/`, data, {
                headers: {
                    Authorization: "Bearer "+ localStorage.getItem("token")
                },
            })
            .then((response)=>{
                console.log(response.status, "check resoinse");
                if(response.status == 201){
                    // console.log(response);
                    // this.tasks = response.data.data
                    this.errorText = "Task added.";
                    setTimeout(() => {
                        this.addTaskpopup = false;
                        this.getTasks();
                        this.getOverallTasksStatus();
                    }, 3000);
                }
                else{
                    console.log("Api error.");
                }
            })
            .catch((error)=>{
                console.log("error", error);
            })

            setTimeout(() => {
                this.errorText = "";
            }, 3000);
        },


        async updateTask(){

            // let data = {
            //     title: document.getElementById("title").value,
            //     description: document.getElementById("description").value
            // }

            await axios.post(`${process.env.VUE_APP_ROOT_API}/assigned/update/task/${this.updateTaskPopup}/`, this.taskData , {
                headers: {
                    Authorization: "Bearer "+ localStorage.getItem("token")
                },
            })
            .then((response)=>{
                // console.log(response.status, "check resoinse");
                if(response.status == 200){
                    // console.log(response);
                    // this.tasks = response.data.data
                    this.errorText = "Task updated.";
                    setTimeout(() => {
                        // this.addTaskpopup = false;
                        this.updateTaskPopup  = null,
                        this.errorText = "", 
                        this.taskData = ""
                        this.getTasks();
                        this.getOverallTasksStatus();
                    }, 3000);
                }
                else{
                    console.log("Api error.");
                }
            })
            .catch((error)=>{
                console.log("error", error);
            })

            setTimeout(() => {
                this.errorText = "";
            }, 3000);
        },

        async deleteTask(){

            // let data = {
            //     title: document.getElementById("title").value,
            //     description: document.getElementById("description").value
            // }

            await axios.delete(`${process.env.VUE_APP_ROOT_API}/assigned/delete/task/${this.deleteTaskPopup}/`, {
                headers: {
                    Authorization: "Bearer "+ localStorage.getItem("token")
                },
            })
            .then((response)=>{
                // console.log(response.status, "check resoinse");
                if(response.status == 200){
                    // console.log(response);
                    // this.tasks = response.data.data
                    this.errorText = "Task deleted.";
                    setTimeout(() => {
                        // this.addTaskpopup = false;
                        this.deleteTaskPopup  = null,
                        // this.errorText = "", 
                        // this.taskData = ""
                        this.getTasks();
                        this.getOverallTasksStatus();
                    }, 3000);
                }
                else{
                    console.log("Api error.");
                }
            })
            .catch((error)=>{
                console.log("error", error);
            })

            setTimeout(() => {
                this.errorText = "";
            }, 3000);
        },

    }
}

</script>

<style scoped>

.heightfix {
  height: calc(100vh - 0px) !important;
}

</style>