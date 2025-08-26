import { createRouter, createWebHistory } from 'vue-router'
import Login from "@/views/Login.vue";
import Register from "@/views/Register.vue";
import Dashboard from "@/views/Dashboard.vue";

import Assigned from "@/views/Assigned.vue";
import Received from "@/views/Received.vue";

import Admin from "@/views/Admin.vue";

import { loginGuards, unAuthenticationGuards, adminGuards } from "@/router/guards";




const routes = [
  {
    path: '/admin',
    name: 'admin',
    component: Admin,
    beforeEnter: adminGuards,
  },
  {
    path: '/dashboard',
    name: 'dashboard',
    component: Dashboard,
    beforeEnter: loginGuards,
  },
     {
    path: '/assigned',
    name: 'assigned',
    component: Assigned,
    beforeEnter: loginGuards,
  },
     {
    path: '/received',
    name: 'received',
    component: Received,
    beforeEnter: loginGuards,
  },
   {
    path: '/',
    name: 'login',
    component: Login,
    beforeEnter: unAuthenticationGuards
  },
  {
    path: '/register',
    name: 'register',
    component: Register,
    beforeEnter: unAuthenticationGuards
  }  
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

export default router
