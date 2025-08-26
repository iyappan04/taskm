import axios from "axios";

const state = {
    userInfo: null,
    isAuthenticated: false,
};
const getters = {
    userInfo: (state) => state.userInfo,
    isAuthenticated: (state) => state.isAuthenticated,
};
const mutations = {
    setUserInfo: (state, data) => {
        state.userInfo = data;
        state.isAuthenticated = true;
    },
    setLogout: (state) => {
        state.userInfo = null;
        state.isAuthenticated = false;
    }
};
const actions = {
    async loginUser({ commit }, credentials) {
        await axios.post(`${process.env.VUE_APP_ROOT_API}/login/`, credentials)
            .then((response) => {
                if (response.status == "200") {
                    console.log("User Data:", response.data);
                    commit("setUserInfo", response.data);
                    localStorage.setItem("token", response.data.access);
                }
                else {
                    console.log("Login Failed.");
                }
            })
            .catch((error) => {
                console.log(error);
            })
    },
    logout({ commit }) {
        commit("setLogout");
        localStorage.removeItem("token");
    }
};

export default {
    namespaced: true,
    state,
    getters,
    mutations,
    actions,
};