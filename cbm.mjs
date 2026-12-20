import {spawnSync} from 'node:child_process'
import {mkdirSync} from 'node:fs'
import {join,dirname} from 'node:path'
import {fileURLToPath} from 'node:url'
const root = dirname(fileURLToPath(import.meta.url))
const cache = join(root, '.cache')
const home = join(cache, 'home')
mkdirSync(home, {recursive:true})
const env = {...process.env,HOME:home,USERPROFILE:home,XDG_CACHE_HOME:cache,XDG_CONFIG_HOME:join(cache,'config'),XDG_DATA_HOME:join(cache,'data')}
const [tool,...rest] = process.argv.slice(2)
const args = !tool ? ['--ui=false'] : tool === 'index' ?
 ['cli','index_repository','--repo-path',root] : ['cli',tool,...rest]
const res = spawnSync(process.execPath,[join(root,'node_modules','codebase-memory-mcp','bin.js'),...args],{cwd:root,env,stdio:'inherit'})
if (res.error) throw res.error
process.exitCode=res.status??1
