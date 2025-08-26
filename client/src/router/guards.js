import store from "@/store";

export const loginGuards = (to, from, next) => {
    if (store.getters['user/isAuthenticated']) {
        next();
    } 
    else{
        next("/");
    }
};

export const unAuthenticationGuards = (to, from, next) => {
    console.log(store.getters['user/isAuthenticated']);
    if (!store.getters['user/isAuthenticated']) {
        next();
    } 
    else{
        next("/dashboard");
    }
};

export const adminGuards = (to, from, next) => {
    if (store.getters['user/isAuthenticated']) {
        const userInfo = store.getters['user/userInfo'];
        if(userInfo && userInfo.isAdmin){
            next();
        }
        else {
            next('/');
        }
    } 
    else{
        next("/");
    }
};