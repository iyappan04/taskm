import { createStore } from 'vuex'
import createPersistedState from "vuex-persistedstate"
import User from './modules/User'

export default createStore({
  modules: {
    user: User
  },
  plugins: [createPersistedState()]
})

